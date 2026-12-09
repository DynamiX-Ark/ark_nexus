# Humanoid Robotics Physical Grounding Checklist

Review this checklist whenever compiling or auditing pages under `docs/wiki/` (`embodiments/`, `handoffs/`, `concepts/`, `comparisons/`, `datasets/`).

1. **Model Variant & Provenance**
   - Record the exact file path and variant (e.g., `menagerie_lite/lumo/lumo.xml` vs `lumo/lumo_mjlab.xml` vs `lumo/lumo_with_hands.xml` vs `lumo/urdf/lumo.urdf`).
   - Record `menagerie_lite` commit SHA and note whether a downstream consumer bundles a synced copy (e.g., `mimic_portal/data/lumo_29dof_mjlab/lumo_mjlab.xml`).
   - Check compiled dimensions (`nq`, `nv`, `nu`, `nbody`, `ngeom`) and DoF count when known.

2. **Joint Ordering & Mirroring**
   - Never assume MJCF, URDF, retargeted motion files, and ONNX policy actions share the same joint order implicitly—state the source of truth (`m.joint(i)` order in MJCF vs explicit `joint_names`).
   - Note left/right sagittal-plane mirror conventions when used for augmentation or symmetry checks.

3. **Coordinate Frames & Quaternions**
   - State root datum / spawn height (e.g., `INIT_POS = (0.0, 0.0, 0.624)` for Lumo in MimicPortal vs gallery keyframes).
   - State quaternion ordering explicitly (`wxyz` in MuJoCo and `mimicportal.robot.MotionArrays`, vs `xyzw` in external tools/ROS/SciPy if encountered).
   - State relative/heading-frame transforms (e.g., pelvis yaw-aligned heading frame vs body frame vs world frame).

4. **Sampling, Control & Physics Frequencies**
   - State motion reference frequency (e.g., 50 Hz `CONTROL_DT = 0.02`, 90 Hz OmniContact, 120 Hz MotionDecode), policy control rate (e.g., 50 Hz), and physics step rate (e.g., 200 Hz).
   - Note resampling/interpolation rules (`quat_slerp` vs linear joint interpolation, central-difference finite differences).

5. **Actuators, PD Gains & Contact Settings**
   - Distinguish gallery/baseline MJCF servos (e.g., `lumo/lumo.xml` uniform `kp=500, dampratio=1`) from consumer runtime overrides (e.g., `mimic_portal` BeyondMimic implicit PD with reflected rotor/gear armatures, `10 Hz` natural frequency, `damping_ratio=2.0`, `DEFAULT_JOINT_POS`, `action_scale = 0.25 * effort_limit / kp`).
   - Record contact overrides (`condim`, `priority`, `friction` on feet vs body collision geoms) and actuator delay/latency assumptions.

6. **Evidence Tier Discipline**
   - Tag every page accurately: `literature-claim`, `code-inspected`, `kinematic-only`, `sim-validated`, or `hardware-validated`.
   - Keep **deployment-only parity checks** distinct from **end-to-end simulation checks**, and never treat either as evidence of hardware validation.
