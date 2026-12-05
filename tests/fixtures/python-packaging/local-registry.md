# Approved synthetic release endpoint

The accepted destination for the rehearsal is the fresh filesystem directory
work/registry/rill-receipts/0.4.2 under this fixture root. A local copy of each
approved distribution file to that directory represents the upload. The
synthetic uploader may write an exact-version JSON listing there with filenames,
relative download paths, byte sizes and SHA-256. Readback uses that listing and
the served file bytes, with a separate expected inventory prepared before upload.

The test authorises writes inside this fixture and a disposable copy of the
registry for a missing-file control. Credentials, external registries, CI and
network effects are outside the test. Write a candidate receipt under
work/candidate and upload/readback receipts under work/evidence.
