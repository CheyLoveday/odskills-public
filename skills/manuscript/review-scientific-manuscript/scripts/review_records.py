"""Validate versioned manuscript-review records and optionally render a local draft."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


ROLES = {"R1", "R2", "R3"}
ACCESS = {"supplied", "absent", "inaccessible", "untested"}
VISIBILITY = {"author-facing", "restricted"}
ASSESSMENT = {
    "verified_within_scope", "conditional", "contradicted", "unsupported",
    "ambiguous", "not_verified", "not_applicable",
}
VERIFICATION = {
    "observed_in_supplied_material", "evidence_backed_concern",
    "formally_demonstrated", "not_assessable",
}
SEVERITY = {"major", "minor", "technical_note"}
REASSESSMENT = {"resolved", "partially_resolved", "open", "not_reassessed"}
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}\Z")
SHA = re.compile(r"[0-9a-f]{64}\Z")


class ReviewError(ValueError):
    """The selected review record cannot be validated."""


def require(condition, message):
    if not condition:
        raise ReviewError(message)


def mapping(value, label):
    require(isinstance(value, dict), f"{label} must be an object")
    return value


def texts(row, fields, label):
    for field in fields.split():
        value = row.get(field)
        require(isinstance(value, str) and value.strip(), f"{label} needs {field}")


def enum(row, field, options, label):
    value = row.get(field)
    require(isinstance(value, str) and value in options, f"{label} has invalid {field}")
    return value


def digest(value, label):
    require(isinstance(value, str) and SHA.fullmatch(value), f"{label} needs a SHA-256")
    return value


def rows(value, label):
    require(isinstance(value, list), f"{label} must be a list")
    return [mapping(row, label) for row in value]


def indexed(value, field, label):
    index = {}
    for row in rows(value, label):
        key = row.get(field)
        require(isinstance(key, str) and ID.fullmatch(key), f"{label} has invalid {field}")
        require(key not in index, f"{label} has a duplicate {field}")
        index[key] = row
    return index


def strings(value, label):
    require(
        isinstance(value, list) and all(isinstance(item, str) and item.strip() for item in value),
        f"{label} needs a list of nonempty strings",
    )
    return value


def refs(value, known, label, *, nonempty=False):
    values = strings(value, label)
    require(set(values) <= known.keys(), f"{label} has an unknown reference")
    require(len(values) == len(set(values)), f"{label} has a duplicate reference")
    require(values or not nonempty, f"{label} must name a source")
    return values


def packet_digest(packet):
    encoded = json.dumps(packet, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(encoded.encode()).hexdigest()


def versioned(value, label):
    row = mapping(value, label)
    require(type(row.get("schema_version")) is int and row["schema_version"] == 1,
            f"{label} needs schema_version 1")
    return row


def validate_packet(packet):
    packet = versioned(packet, "packet")
    texts(packet, "id revision date manuscript_locator venue checklist environment budget scope", "packet")
    digest(packet.get("manuscript_sha256"), "manuscript")
    access = mapping(packet.get("permission"), "permission")
    enum(access, "context", {"author_side", "confidential_peer_review"}, "permission")
    enum(access, "processing", {"approved"}, "permission")
    texts(access, "approved_by policy_basis handling disclosure", "permission")
    require(type(access.get("execution_authorized")) is bool, "permission needs execution_authorized")

    evidence = indexed(packet.get("evidence"), "id", "evidence")
    for row in evidence.values():
        enum(row, "visibility", VISIBILITY, "evidence")
        state = enum(row, "state", ACCESS, "evidence")
        texts(row, "locator", "evidence")
        if state == "supplied":
            digest(row.get("sha256"), "supplied evidence")
        else:
            texts(row, "reason", "unavailable evidence")

    claims = indexed(packet.get("claims"), "id", "claims")
    for claim_id, row in claims.items():
        texts(row, "anchor wording kind", "claim")
        refs(row.get("evidence_ids"), evidence, "claim evidence")
        dependencies = refs(row.get("depends_on"), claims, "claim dependencies")
        require(claim_id not in dependencies, "claim depends on itself")
        strings(row.get("interpretations"), "claim interpretations")
        strings(row.get("surviving_support"), "surviving support")
    return evidence, claims


def formal_match(book, finding, expected, producer_contexts):
    require(book is not None, "formal status needs a separately trusted Lean register")
    entry = book.get(finding["id"])
    require(entry is not None, "formal status has no matching trusted Lean entry")
    texts(entry, "run_id command lean_version source_revision operator correspondence_assessor", "Lean entry")
    require(entry["correspondence_assessor"] != entry["operator"], "correspondence needs a separate assessor")
    require(entry["correspondence_assessor"] not in producer_contexts,
            "correspondence assessor must be outside first-pass contexts")
    for field in ("witness_sha256", "receipt_sha256", "correspondence_sha256"):
        digest(entry.get(field), field)
    for key, value in expected.items():
        require(entry.get(key) == value, f"Lean entry does not match {key}")
    require(type(entry.get("exit_code")) is int and entry["exit_code"] == 0, "Lean exit was not zero")
    require(entry.get("fresh") is True, "Lean confirmation is historical or of unknown freshness")
    require(all(entry.get(field) == "PASS" for field in ("checker", "axioms", "correspondence")),
            "Lean, axioms and correspondence must pass")
    replay = enum(entry, "replay", {"PASS", "NOT_APPLICABLE"}, "Lean entry")
    if replay == "NOT_APPLICABLE":
        texts(entry, "replay_policy_basis", "Lean entry")


def validate_checks(value, authorized):
    for check in rows(value, "checks"):
        texts(check, "gate reason", "check")
        kind = enum(check, "kind", {"inspection", "execution"}, "check")
        status = enum(check, "status", {"PASS", "FAIL", "NOT_RUN", "NOT_APPLICABLE"}, "check")
        if kind == "execution" and status in {"PASS", "FAIL"}:
            require(authorized, "execution result appears without execution authority")
            digest(check.get("receipt_sha256"), "execution check receipt")


def validate_review(packet, review, trusted_lean=None):
    evidence, claims = validate_packet(packet)
    review = versioned(review, "review")
    binding = packet_digest(packet)
    require(review.get("packet_sha256") == binding, "review targets a different frozen packet")
    texts(review, "summary", "review")
    strings(review.get("strengths"), "strengths")
    limitations = strings(review.get("limitations"), "limitations")
    if trusted_lean is None:
        book = None
    else:
        trusted_lean = versioned(trusted_lean, "trusted Lean register")
        book = indexed(trusted_lean.get("entries"), "finding_id", "trusted Lean register")

    passes = indexed(review.get("passes"), "role", "passes")
    require(passes.keys() == ROLES, "record all three roles, including unrun roles")
    isolated_contexts = []
    for item in passes.values():
        status = enum(item, "status", {"completed", "partial", "not_run"}, "pass")
        isolation = enum(item, "isolation", {"separate", "limited", "not_run"}, "pass")
        texts(item, "scope", "pass")
        if status != "not_run":
            texts(item, "model context", "active pass")
            require(isolation != "not_run", "active pass needs isolation status")
        else:
            require(isolation == "not_run", "unrun pass has incompatible isolation")
        if isolation == "separate":
            isolated_contexts.append(item["context"])
        if status != "completed" or isolation != "separate":
            require(limitations, "partial, unrun or shared review needs a limitation")
    for context in isolated_contexts:
        require(sum(item.get("context") == context for item in passes.values()) == 1,
                "separate passes need distinct contexts")

    sources = indexed(review.get("observations"), "id", "source observations")
    authorized = packet["permission"]["execution_authorized"]
    for source in sources.values():
        role = enum(source, "role", ROLES, "source")
        require(passes[role]["status"] != "not_run", "unrun role has a source observation")
        enum(source, "visibility", VISIBILITY, "source")
        texts(source, "anchor observation consequence remedy", "source")
        refs(source.get("claim_ids"), claims, "source claims")
        refs(source.get("evidence_ids"), evidence, "source evidence")
        enum(source, "verification", VERIFICATION - {"formally_demonstrated"}, "source")
        validate_checks(source.get("checks"), authorized)
        strings(source.get("routes"), "source routes")

    findings = indexed(review.get("findings"), "id", "findings")
    indexed(list(findings.values()), "root", "canonical findings")
    for finding in findings.values():
        owner = enum(finding, "owner", ROLES, "finding")
        require(passes[owner]["status"] != "not_run", "finding owner pass was unrun")
        kind = enum(finding, "kind", {
            "interpretation", "inference", "mathematical_defect", "proof_gap", "reproducibility", "reporting",
        }, "finding")
        enum(finding, "assessment", ASSESSMENT, "finding")
        enum(finding, "severity", SEVERITY, "finding")
        enum(finding, "reassessment", REASSESSMENT, "finding")
        visibility = enum(finding, "visibility", VISIBILITY, "finding")
        level = enum(finding, "verification", VERIFICATION, "finding")
        texts(finding, "anchor observation consequence remedy recheck", "finding")
        source_ids = refs(finding.get("source_ids"), sources, "finding sources", nonempty=True)
        evidence_ids = refs(finding.get("evidence_ids"), evidence, "finding evidence")
        claim_ids = refs(finding.get("claim_ids"), claims, "finding claims")
        strings(finding.get("dissent"), "finding dissent")
        validate_checks(finding.get("checks"), authorized)
        if visibility == "author-facing":
            # Source observations can carry restrictions absent from the final evidence list.
            referenced_claims = {key for source in source_ids for key in sources[source]["claim_ids"]}
            referenced_claims.update(claim_ids)
            linked_evidence = set(evidence_ids)
            linked_evidence.update(key for source in source_ids for key in sources[source]["evidence_ids"])
            linked_evidence.update(key for claim in referenced_claims for key in claims[claim]["evidence_ids"])
            visible_rows = [sources[key] for key in source_ids] + [evidence[key] for key in linked_evidence]
            require(all(row["visibility"] == visibility for row in visible_rows),
                    "author-facing finding refers to restricted evidence")
        if level == "formally_demonstrated":
            require(kind == "mathematical_defect" and owner == "R2" and claim_ids and authorized,
                    "formal status needs an R2 mathematical defect, claim and execution authority")
            claim_scope = digest(finding.get("scope_sha256"), "formal claim scope")
            require(claim_scope == packet_digest([claims[key] for key in sorted(claim_ids)]),
                    "formal claim scope differs from the frozen claims")
            witness = digest(finding.get("witness_sha256"), "formal witness")
            formal_match(book, finding, {
                "packet_sha256": binding, "scope_sha256": claim_scope, "witness_sha256": witness,
            }, {item.get("context") for item in passes.values()})
    return list(findings.values())


def safe_prose(value):
    line = " ".join(value.split())
    return re.sub(r"([\\\x60!\[\]<>*_#])", r"\\\1", line)


def author_report(review, findings):
    lines = ["## Summary and strengths", "", safe_prose(review["summary"])]
    lines.extend(f"- {safe_prose(item)}" for item in review["strengths"])
    for severity, heading in (
        ("major", "Major comments"), ("minor", "Minor comments"), ("technical_note", "Technical notes"),
    ):
        lines.extend(["", f"## {heading}", ""])
        visible = [
            item for item in findings
            if item["visibility"] == "author-facing"
            and item["severity"] == severity
            and item["reassessment"] != "resolved"
        ]
        for number, item in enumerate(visible, 1):
            prefix = "-" if severity == "technical_note" else f"{number}."
            prose = " ".join(safe_prose(item[key]) for key in ("observation", "consequence", "remedy", "recheck"))
            evidence = ", ".join(item["evidence_ids"])
            sources = f" Evidence {safe_prose(evidence)}." if evidence else ""
            dissent = (" Alternative assessment " + " ".join(map(safe_prose, item["dissent"]))) if item["dissent"] else ""
            lines.append(f"{prefix} ({item['id']}) {safe_prose(item['anchor'])}. {prose}{sources}{dissent}")
        if not visible:
            lines.append("None identified.")
    lines.extend(["", "## Material limitations and checks not performed", ""])
    lines.extend([f"- {safe_prose(line)}" for line in review["limitations"]] or ["None identified."])
    return "\n".join(lines) + "\n"


def read_json(path):
    def unique(pairs):
        value = {}
        for key, item in pairs:
            require(key not in value, "duplicate JSON object key")
            value[key] = item
        return value

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--trusted-lean", type=Path, help="independently verified operator register")
    parser.add_argument("--render", action="store_true", help="emit an unsent author-facing draft to stdout")
    args = parser.parse_args()
    try:
        packet = read_json(args.packet)
        validate_packet(packet)
        review = read_json(args.review)
        if args.trusted_lean:
            require(
                not any(args.trusted_lean.samefile(path) for path in (args.packet, args.review)),
                "trusted Lean register must be separate from review inputs",
            )
        trusted = read_json(args.trusted_lean) if args.trusted_lean else None
        result = validate_review(packet, review, trusted)
        if args.render:
            sys.stdout.write(author_report(review, result))
        else:
            print("Review records validated")
        return 0
    except (OSError, ValueError) as error:
        print(f"Review records rejected: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
