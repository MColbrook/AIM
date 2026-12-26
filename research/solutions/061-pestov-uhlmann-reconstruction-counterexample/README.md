# AIM 061 — A counterexample to universal invertibility of the Pestov–Uhlmann reconstruction operator

[AIM 061](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/061-pestov-uhlmann-fredholm-invertibility.md) asks whether the Pestov–Uhlmann reconstruction operator $I+W^2$ is invertible on complex $L^2$ for every smooth compact oriented simple surface.

**Solution claimed** pending independent verification. The proposed counterexample is a smooth disk with strictly convex boundary and unique geodesics depending smoothly on their endpoints. It admits a nonzero smooth function with $Wf=if$. Hence $(I+W^2)f=0$ for the stated entry condition and fiber average. This concerns the Fredholm reconstruction step. The scalar geodesic X-ray transform itself remains injective. A uniform estimate in the proof uses a finite computer-assisted inequality.

[Paper](https://yuiyuiui.github.io/AI4MResearch/papers/pestov-uhlmann-reconstruction-counterexample/)

OpenAI Codex developed the mathematical argument, wrote and ran the verification code, drafted the manuscript and checked the reasoning.

**Keywords**

Pestov–Uhlmann reconstruction operator, geodesic X-ray transform, Fredholm inversion, simple surfaces, integral geometry.

The AI4MResearch release is at commit `bfcfe5911ba7e28799ab7c20fcee64d2708d8d20`.
