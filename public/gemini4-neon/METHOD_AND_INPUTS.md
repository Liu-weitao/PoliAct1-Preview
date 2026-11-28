# Method and inputs

PoliAct1-Preview is a general-purpose robot manipulation system built on a pluggable base-model design, so that different foundation models can be attached to carry out the complete manipulation pipeline. We previously published results with qwen3.8-max as the base model; this update presents results with Gemini4-neon as the base model.

The agent includes a general skill library that was fully fixed before evaluation. During evaluation, the system autonomously handles perception, planning and manipulation based on its observations. Its adaptation to LADDER was limited to basic capability alignment with the task environments and to general, non-task-specific issues. The policy has no access to implicit information such as the task ID, simulator object poses, evaluation outcome labels or scoring traces. The system's inputs are limited to public instructions, RGB images, depth, camera calibration parameters and robot proprioception.

