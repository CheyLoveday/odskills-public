import Pilot.Base

namespace Pilot

def output : Nat := input + 1
theorem output_is_four : output = 4 := congrArg (fun n => n + 1) input_is_three

end Pilot
