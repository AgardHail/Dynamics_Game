import time
import math
import random

class AtSc505Game:
    def __init__(self):
        self.reset_run()

    def reset_run(self):
        self.hp = 100
        self.max_hp = 100
        self.score = 0
        self.total_possible = 100
        self.rank = "Meteorology Cadet"
        self.missed_topics = []

    def slow_print(self, text, delay=0.008):
        for char in text:
            print(char, end="", flush=True)
            time.sleep(delay)
        print()

    def print_header(self, title):
        print("\n" + "=" * 72)
        print(f"  {title}")
        print(f"  HP: {self.hp}/{self.max_hp} | Exam Score: {self.score}/{self.total_possible} | Rank: {self.rank}")
        print("=" * 72 + "\n")

    def take_damage(self, dmg, reason, topic):
        self.hp = max(0, self.hp - dmg)
        self.missed_topics.append(topic)
        print(f"\n[!] CRITICAL HIT! -{dmg} HP ({reason})")
        print(f"    Current HP: {self.hp}/{self.max_hp}")
        if self.hp <= 0:
            self.game_over()

    def heal_or_bonus(self, pts, msg):
        self.score += pts
        print(f"\n[+] +{pts} PTS! {msg}")

    def game_over(self):
        print("\n" + "#" * 72)
        print("  FATALITY! Your Rossby number exceeded 1 in the mid-latitudes.")
        print(f"  Final Score: {self.score}/{self.total_possible}")
        if self.missed_topics:
            print("  Topics to Review:", ", ".join(set(self.missed_topics)))
        print("#" * 72)
        retry = input("\nRespawn with a newly randomized question bank? (Y/N): ").strip().upper()
        if retry == "Y":
            self.reset_run()
            self.run()
        else:
            exit()

    def get_choice(self, prompt, valid_options):
        while True:
            ans = input(f"\n{prompt} ({'/'.join(valid_options)}): ").strip().upper()
            if ans in valid_options:
                return ans
            print(f"Invalid input. Choose from {', '.join(valid_options)}.")

    def get_float(self, prompt):
        while True:
            try:
                return float(input(f"\n{prompt}: ").strip())
            except ValueError:
                print("Enter a valid number (e.g., -4.25 or 6.35).")

    def run_derivation_chain(self, title, steps, pts_per_step, topic):
        """
        Walks the player interactively through a multi-step mathematical derivation.
        Each step shows the current line of math and asks for the next valid step.
        """
        print(f"\n>>> INTERACTIVE DERIVATION: {title} <<<")
        for idx, step in enumerate(steps, 1):
            print(f"\n  [Step {idx}/{len(steps)}] {step['prompt']}")
            if "given" in step:
                print(f"    Current Equation: {step['given']}")
            for k, v in step["opts"].items():
                print(f"      {k}) {v}")

            choice = self.get_choice(f"Select Step {idx}", list(step["opts"].keys()))
            if choice == step["ans"]:
                self.heal_or_bonus(pts_per_step, step["win"])
            else:
                self.take_damage(10, step["loss"], topic)
                print(f"    -> Correct Step {idx} was [{step['ans']}]: {step['opts'][step['ans']]}")

        print("\n  --- Full Derivation Recap ---")
        for idx, step in enumerate(steps, 1):
            print(f"    Step {idx}: {step['recap']}")
        print("  -----------------------------\n")

    # =========================================================================
    # STAGE 1: BATTLEFIELD 6 (Step-by-Step Continuity Derivation + Circulation)
    # =========================================================================
    def stage_1_battlefield(self):
        self.print_header("STAGE 1: BATTLEFIELD 6 — CASPIAN BORDER (15 PTS)")
        self.slow_print("Artillery shells rain down on Caspian Border. Recon squads track fluid loops and air density changes.")

        # --- 1A: Circulation Concept (5 pts) ---
        q1a_pool = [
            {
                "q": "[1a] Circulation is defined as C = ∮ u · dl. If relative vorticity ζ = 0 everywhere inside a closed trench loop, can C still be nonzero?",
                "opts": {
                    "A": "No, by Stokes' Theorem C must always equal zero if ζ = 0 inside.",
                    "B": "Yes, if the domain is multiply connected (e.g., an obstacle/island void inside the loop).",
                    "C": "Yes, because circulation only depends on horizontal density gradients."
                },
                "ans": "B",
                "win": "Stokes' Theorem requires a simply connected region! Obstacles/voids allow nonzero circulation.",
                "loss": "Stokes' theorem fails if there's an obstacle/island void inside the contour!"
            },
            {
                "q": "[1a] How is vertical relative vorticity ζ related to circulation C over an infinitesimal area dA?",
                "opts": {
                    "A": "ζ = lim(dA->0) (C / dA) — circulation per unit area.",
                    "B": "ζ = C * dA — total circulation multiplied by loop area.",
                    "C": "ζ = -∇·C — horizontal divergence of circulation."
                },
                "ans": "A",
                "win": "Direct hit! Vorticity is microscopic circulation per unit area (C = ∬ ζ dA).",
                "loss": "By Stokes' theorem, C = ∬ (∇ × u)·n dA, so ζ = C / dA in the limit."
            }
        ]
        pick_a = random.choice(q1a_pool)
        print("\n" + pick_a["q"])
        for k, v in pick_a["opts"].items():
            print(f"  {k}) {v}")
        if self.get_choice("Your tactical call", ["A", "B", "C"]) == pick_a["ans"]:
            self.heal_or_bonus(5, pick_a["win"])
        else:
            self.take_damage(15, pick_a["loss"], "Circulation & Vorticity")

        # --- 1B: Step-by-Step Continuity Derivation (2 steps x 5 pts = 10 pts) ---
        continuity_steps = [
            {
                "prompt": "Derive the velocity divergence form starting from mass divergence continuity:",
                "given": "∂ρ/∂t + ∇·(ρu) = 0   (Eulerian reference frame)",
                "opts": {
                    "A": "Expand ∇·(ρu) using the product rule: ∂ρ/∂t + ρ(∇·u) + u·∇ρ = 0",
                    "B": "Pull ρ out immediately: ∂ρ/∂t + ρ(∇·u) = 0",
                    "C": "Replace ∂ρ/∂t with 0 because density never changes locally"
                },
                "ans": "A",
                "win": "Product rule applied cleanly! ∇·(ρu) = ρ(∇·u) + u·∇ρ.",
                "loss": "Never pull ρ out of ∇·(ρu) before expanding! Use the product rule.",
                "recap": "∂ρ/∂t + ρ(∇·u) + u·∇ρ = 0"
            },
            {
                "prompt": "Group the local and advective density derivatives into a material derivative (Dρ/Dt):",
                "given": "(∂ρ/∂t + u·∇ρ) + ρ(∇·u) = 0",
                "opts": {
                    "A": "Substitute Dρ/Dt = ∂ρ/∂t + u·∇ρ and solve for divergence: ∇·u = -(1/ρ)(Dρ/Dt)",
                    "B": "Substitute ∂ρ/∂t = ∇·u + ρ",
                    "C": "Set Dρ/Dt = u·∇ρ and solve: ∇·u = -(1/ρ)(∂ρ/∂t)"
                },
                "ans": "A",
                "win": "Derivation complete! ∇·u = -(1/ρ)(Dρ/Dt) connects Eulerian divergence to Lagrangian density change.",
                "loss": "Remember Dρ/Dt = ∂ρ/∂t + u·∇ρ, which isolates ∇·u = -(1/ρ)(Dρ/Dt).",
                "recap": "Dρ/Dt + ρ(∇·u) = 0  ==>  ∇·u = -(1/ρ)(Dρ/Dt)"
            }
        ]
        self.run_derivation_chain(
            "Continuity Equation (Mass Divergence -> Velocity Divergence)",
            continuity_steps,
            pts_per_step=5,
            topic="Continuity Derivation"
        )

    # =========================================================================
    # STAGE 2: OVERWATCH (Dynamic Numerical Vorticity & Step-by-Step PV)
    # =========================================================================
    def stage_2_overwatch(self):
        self.print_header("STAGE 2: OVERWATCH — PAYLOAD ESCORT & GIBRALTAR (15 PTS)")

        # --- 2A: Numerical Absolute Vorticity Conservation (8 pts) ---
        routes = [
            ("King's Row", 51, "Dorado", 20),
            ("Volskaya", 60, "Numbani", 10),
            ("Eichenwalde", 48, "Oasis", 25),
            ("Route 66", 35, "Nepal", 55),
            ("Dorado", 20, "King's Row", 51)
        ]
        start_map, lat1, end_map, lat2 = random.choice(routes)
        zeta1_e5 = random.choice([0.0, 1.5, -1.0, 2.0])
        omega = 7.292e-5
        f1 = 2 * omega * math.sin(math.radians(lat1))
        f2 = 2 * omega * math.sin(math.radians(lat2))
        expected_zeta2_e5 = zeta1_e5 + (f1 - f2) * 1e5

        self.slow_print(f"Tracer blinks from {start_map} ({lat1}°N) to {end_map} ({lat2}°N) conserving absolute vorticity (η = ζ + f).")
        print(f"\n[2a] Initial relative vorticity is ζ_1 = {zeta1_e5:.1f} × 10^-5 s^-1 (use Ω = 7.292e-5 s^-1).")
        print(f"     Calculate final relative vorticity ζ_2 at {lat2}°N in units of 10^-5 s^-1:")
        user_val = self.get_float("Enter ζ_2 (in 10^-5 s^-1)")
        if abs(user_val - expected_zeta2_e5) <= 0.35:
            self.heal_or_bonus(8, f"Pulse Bomb stuck! Exact ζ_2 = {expected_zeta2_e5:.2f} × 10^-5 s^-1.")
        else:
            self.take_damage(15, f"Missed the blink! ζ_2 = ζ_1 + f({lat1}°) - f({lat2}°) = {expected_zeta2_e5:.2f} × 10^-5 s^-1.", "Absolute Vorticity Conservation")
        print(f"    [Step-by-Step]: f_1 = 2Ω sin({lat1}°) = {f1*1e5:.2f}e-5, f_2 = 2Ω sin({lat2}°) = {f2*1e5:.2f}e-5")
        print(f"    [Step-by-Step]: ζ_1 + f_1 = ζ_2 + f_2  ==>  ζ_2 = {zeta1_e5:.2f} + ({f1*1e5:.2f} - {f2*1e5:.2f}) = {expected_zeta2_e5:.2f} × 10^-5 s^-1")

        # --- 2B: Potential Vorticity Over Ridge (7 pts) ---
        h1, h2 = random.choice([(10, 6), (12, 8), (50, 10)])
        print(f"\n[2b] At Watchpoint: Gibraltar (36°N), a parcel with ζ_1 = 0 moves UP over a ridge where fluid depth H shrinks from {h1} km to {h2} km.")
        print("     Conserving Potential Vorticity PV = (ζ + f)/H at constant latitude, what happens to ζ at the crest?")
        opts = {
            "A": f"ζ becomes negative (anticyclonic: ζ_2 = ({h2}/{h1} - 1)f) due to vortex squashing.",
            "B": "ζ stays 0 because latitude didn't change.",
            "C": f"ζ becomes positive (cyclonic: ζ_2 = ({h1}/{h2} - 1)f) due to vortex stretching."
        }
        for k, v in opts.items():
            print(f"  {k}) {v}")
        if self.get_choice("Choose your ability", ["A", "B", "C"]) == "A":
            self.heal_or_bonus(7, f"Correct! H_2 ({h2} km) < H_1 ({h1} km) squashes the column, reducing η and making ζ < 0.")
        else:
            self.take_damage(15, "Vortex squashing! Decreasing H forces (ζ + f) to decrease proportionally, so ζ becomes negative.", "Potential Vorticity Conservation")
        print(f"    [Step-by-Step]: (0 + f)/{h1} = (ζ_2 + f)/{h2}  ==>  ζ_2 = f({h2}/{h1} - 1) = {((h2/h1)-1):.2f} f < 0")

    # =========================================================================
    # STAGE 3: MORTAL KOMBAT (Step-by-Step Scale Analysis & QG Omega)
    # =========================================================================
    def stage_3_mortal_kombat(self):
        self.print_header("STAGE 3: MORTAL KOMBAT — SCALE ANALYSIS & QG OMEGA (20 PTS)")
        self.slow_print("ROUND 1... FIGHT! Raiden challenges you on Mid-Latitude (45°N) vs. Tropical (5°N) Scale Analysis and QG Omega!")

        # --- 3A: Step-by-Step Scale Analysis Derivation (2 steps x 5 pts = 10 pts) ---
        regime = random.choice(["midlat", "tropical"])
        if regime == "midlat":
            scale_steps = [
                {
                    "prompt": "Mid-Latitude Arena (45°N): Given U ~ 10 m/s, L ~ 10^6 m, T ~ 10^5 s, f_0 ~ 10^-4 s^-1, β ~ 10^-11 m^-1 s^-1. Scale Du/Dt vs. f_0 U:",
                    "given": "Du/Dt - (f_0 + βy)v = -∂Φ/∂x",
                    "opts": {
                        "A": "Du/Dt ~ U/T ~ 10^-4 m/s² and f_0 U ~ 10^-3 m/s², so Ro = (Du/Dt)/(f_0 U) = U/(f_0 L) ~ 0.1 << 1",
                        "B": "Du/Dt ~ 10^-2 m/s² and f_0 U ~ 10^-4 m/s², so Ro ~ 100 >> 1",
                        "C": "Du/Dt ~ 10^-3 m/s² and f_0 U ~ 10^-3 m/s², so Ro ~ 1.0"
                    },
                    "ans": "A",
                    "win": "First hit! Acceleration is O(0.1) smaller than the Coriolis term.",
                    "loss": "U/T = (10)/(10^5) = 10^-4 m/s², while f_0 U = (10^-4)(10) = 10^-3 m/s² -> Ro ~ 0.1.",
                    "recap": "Ro = U / (f_0 L) ~ 0.1 << 1"
                },
                {
                    "prompt": "Now scale the βy Coriolis variation term (β L U) relative to f_0 U to obtain leading-order geostrophic balance:",
                    "given": "Ro ~ 0.1;  βy v ~ β L U = (10^-11)(10^6)(10) = 10^-4 m/s²",
                    "opts": {
                        "A": "βL / f_0 ~ 0.1; neglect both Du/Dt and βy at leading order -> f_0 k × v_g ≈ -∇_p Φ (retain β in vorticity advection only)",
                        "B": "βL / f_0 ~ 10; retain βy in geostrophic wind v_g = (1/f) k × ∇Φ",
                        "C": "βL / f_0 ~ 0; drop β everywhere including the vorticity equation"
                    },
                    "ans": "A",
                    "win": "FLAWLESS VICTORY! Keeping f_0 constant in v_g makes v_g non-divergent while retaining β in vorticity advection!",
                    "loss": "βL/f_0 = (10^-11 * 10^6)/10^-4 = 0.1; neglect βy in momentum balance for consistency, keep it in vorticity!",
                    "recap": "βL / f_0 ~ 0.1  ==>  f_0 k × v_g ≈ -∇_p Φ (leading order)"
                }
            ]
        else:
            scale_steps = [
                {
                    "prompt": "Tropical Outworld Spire (5°N): Same U ~ 10 m/s, L ~ 10^6 m, but f_0 = 2Ω sin(5°) ~ 1.27 × 10^-5 s^-1. Compute the Rossby number Ro:",
                    "given": "Ro = U / (f_0 L)",
                    "opts": {
                        "A": "Ro = 10 / (1.27e-5 * 10^6) ≈ 0.79 ~ O(1) — Coriolis no longer dominates inertial acceleration!",
                        "B": "Ro ≈ 0.01 << 1 — geostrophic balance is even stronger at the equator.",
                        "C": "Ro ≈ 0.1 — identical to mid-latitudes."
                    },
                    "ans": "A",
                    "win": "First hit! Small f near the equator makes Ro ~ O(1), breaking standard geostrophy.",
                    "loss": "At 5°N, f_0 ~ 1.27e-5 s^-1, so Ro = 10 / 12.7 ≈ 0.79 ~ O(1).",
                    "recap": "At 5°N, f_0 ~ 1.27e-5 s^-1  ==>  Ro = U/(f_0 L) ~ 0.8 ~ O(1)"
                },
                {
                    "prompt": "What happens to βL / f_0 near the equator, and how does tropical momentum balance shift?",
                    "given": "β = 2Ω cos(5°)/a ≈ 2.28 × 10^-11 m^-1 s^-1, L ~ 10^6 m, f_0 ~ 1.27 × 10^-5 s^-1",
                    "opts": {
                        "A": "βL / f_0 ≈ 1.8 ~ O(1); β-plane variations are huge, QG breaks down, and tropical waves/diabatic heating govern the flow.",
                        "B": "βL / f_0 ≈ 0.001; β vanishes at the equator.",
                        "C": "Thermal wind balance becomes exact right on the equator."
                    },
                    "ans": "A",
                    "win": "BRUTALITY! Both Ro ~ O(1) and βL/f_0 > 1 break QG scaling in the tropics.",
                    "loss": "cos(φ) is maximum near the equator while sin(φ) -> 0, so βL/f_0 becomes O(1) or larger!",
                    "recap": "βL / f_0 ≈ 1.8 ~ O(1)  ==>  Mid-latitude QG scaling breaks down"
                }
            ]

        self.run_derivation_chain(
            "Momentum Equation Scale Analysis (Mid-Lat vs. Tropical)",
            scale_steps,
            pts_per_step=5,
            topic="Scale Analysis (Mid-Lat vs Tropical)"
        )

        # --- 3B: QG Omega Equation Scenario (10 pts) ---
        q3b_pool = [
            {
                "q": "[3b] QG Omega Equation (Northern Hemisphere): A 500 mb trough approaches Grand Forks with strong Cyclonic Vorticity Advection (CVA) aloft and weak advection at the surface. What is the vertical motion?",
                "opts": {
                    "A": "Rising motion (ω < 0), because -(f_0/σ) ∂/∂p [-v_g·∇_p(ζ_g + f)] > 0.",
                    "B": "Sinking motion (ω > 0), because CVA aloft forces subsidence.",
                    "C": "Zero vertical motion (ω = 0), because v_g is non-divergent."
                },
                "ans": "A",
                "win": "FATALITY! Positive differential cyclonic vorticity advection (increasing with height) forces ω < 0 (rising motion).",
                "loss": "Downstream of an upper trough, CVA increases with height (as p decreases), making the forcing > 0 -> ω < 0 (rising)."
            },
            {
                "q": "[3b] QG Omega Equation (Northern Hemisphere): Low-level Cold Air Advection (CAA) occurs beneath an upper-level ridge (AVA increasing with height). What vertical motion results?",
                "opts": {
                    "A": "Strong sinking motion (ω > 0), as both forcings are negative.",
                    "B": "Strong rising motion (ω < 0), as both forcings are positive.",
                    "C": "Ekman suction upward motion."
                },
                "ans": "A",
                "win": "FINISH HIM! Both CAA (-R/σp ∇²(-v_g·∇T) < 0) and AVA increasing with height force ω > 0 (subsidence).",
                "loss": "Cold advection and anticyclonic vorticity advection aloft both yield negative forcing -> ω > 0 (sinking)."
            },
            {
                "q": "[3b] QG Omega Equation (Boundary Layer): Cyclonic geostrophic vorticity exists in the friction layer (Ekman pumping). What sign of ω does differential friction produce?",
                "opts": {
                    "A": "ω < 0 (rising motion), because (f_0/σ) ∂/∂p (K ζ_g) > 0.",
                    "B": "ω > 0 (sinking motion), because friction always suppresses ascent.",
                    "C": "ω = 0, because friction only acts horizontally."
                },
                "ans": "A",
                "win": "PERFECT! Cyclonic vorticity in the boundary layer drives frictional convergence (Ekman pumping) and rising motion (ω < 0).",
                "loss": "Check Bluestein Table 5.1: Cyclonic vorticity in the boundary layer -> Ekman pumping -> ω < 0 (rising)."
            }
        ]
        pick_3b = random.choice(q3b_pool)
        print("\n" + pick_3b["q"])
        for k, v in pick_3b["opts"].items():
            print(f"  {k}) {v}")
        if self.get_choice("Execute Finishing Move", ["A", "B", "C"]) == pick_3b["ans"]:
            self.heal_or_bonus(10, pick_3b["win"])
        else:
            self.take_damage(20, pick_3b["loss"], "QG Omega Equation Forcing")

    # =========================================================================
    # STAGE 4: CALL OF DUTY WARZONE (Dynamic Wavelengths & Wave Basics)
    # =========================================================================
    def stage_4_cod_warzone(self):
        self.print_header("STAGE 4: CALL OF DUTY WARZONE — SURFACE GRAVITY WAVES (15 PTS)")
        lx, ly = random.choice([(2, 1), (4, 2), (2, 2), (6, 3)])
        k_val = 2 * math.pi / lx
        l_val = 2 * math.pi / ly
        k_tot = math.sqrt(k_val**2 + l_val**2)

        self.slow_print(f"Monsoon rains flood the Warzone tarmac. A tank generates surface gravity waves with λ_x = {lx} m and λ_y = {ly} m.")
        print(f"\n[4a] Calculate the total wavenumber magnitude K = sqrt(k^2 + l^2) in m^-1 (to 2 decimal places):")
        user_k = self.get_float("Enter K (in m^-1)")
        if abs(user_k - k_tot) <= 0.15:
            self.heal_or_bonus(8, f"UAV Online! K = {k_tot:.2f} m^-1.")
        else:
            self.take_damage(10, f"Missed target! K = {k_tot:.2f} m^-1.", "Wavenumber Vector & Magnitude")
        print(f"    [Step-by-Step]: k = 2π/λ_x = 2π/{lx} = {k_val:.2f} m^-1,  l = 2π/λ_y = 2π/{ly} = {l_val:.2f} m^-1")
        print(f"    [Step-by-Step]: K = sqrt(k² + l²) = sqrt({k_val:.2f}² + {l_val:.2f}²) = {k_tot:.2f} m^-1")

        print("\n[4b] Express a wave with zero phase shift in complex exponential and trigonometric form. For waves that do not grow/decay in time, what do we focus on?")
        print("  A) Ψ = Re[A e^{i(kx + ly - νt)}] = Re[A cos(kx + ly - νt) + i A sin(kx + ly - νt)]; focus on the Real component.")
        print("  B) Ψ = Im[A e^{i(kx + ly - νt)}]; focus on the Imaginary component.")
        print("  C) Ψ = A e^{(kx + ly + νt)}; focus on exponential growth.")
        if self.get_choice("Confirm Killstreak", ["A", "B", "C"]) == "A":
            self.heal_or_bonus(7, "Tactical Nuke ready! Physical fields are real, so we take Re[Ψ] = A cos(kx + ly - νt).")
        else:
            self.take_damage(10, "Physical observables must be real! Take Re[Ψ].", "Complex Wave Representation")

    # =========================================================================
    # STAGE 5: FORTNITE (Step-by-Step Rossby Dispersion Derivation + Kelvin Waves)
    # =========================================================================
    def stage_5_fortnite(self):
        self.print_header("STAGE 5: FORTNITE — ROSSBY & KELVIN WAVES (20 PTS)")
        self.slow_print("Storm circle closes over a mid-latitude β-plane and an equatorial coastline!")

        # --- 5A: Step-by-Step Rossby Wave Dispersion Derivation (3 steps x 4 pts = 12 pts) ---
        rossby_steps = [
            {
                "prompt": "Rewrite the linearized β-plane vorticity equation in terms of perturbation streamfunction ψ' (where ζ' = ∇²ψ' and v' = ∂ψ'/∂x):",
                "given": "∂ζ'/∂t + ū(∂ζ'/∂x) + βv' = 0",
                "opts": {
                    "A": "(∂/∂t)(∇²ψ') + ū(∂/∂x)(∇²ψ') + β(∂ψ'/∂x) = 0",
                    "B": "(∂ψ'/∂t) + ū(∂ψ'/∂x) + β∇²ψ' = 0",
                    "C": "(∂/∂t)(∇²ψ') - ū(∂ψ'/∂y) - β(∂ψ'/∂y) = 0"
                },
                "ans": "A",
                "win": "Clean substitution! ζ' = ∇²ψ' and v' = ∂ψ'/∂x.",
                "loss": "Remember ζ' = ∂v'/∂x - ∂u'/∂y = ∇²ψ' and v' = ∂ψ'/∂x.",
                "recap": "(∂/∂t)(∇²ψ') + ū(∂/∂x)(∇²ψ') + β(∂ψ'/∂x) = 0"
            },
            {
                "prompt": "Substitute a zonal plane wave solution ψ' = Re[A e^{i(kx - νt)}] (so ∂/∂t -> -iν, ∂/∂x -> ik, ∇² -> -k²) and solve for frequency ν:",
                "given": "(-iν)(-k²) + ū(ik)(-k²) + β(ik) = 0   ==>   νk - ūk² + β = 0",
                "opts": {
                    "A": "ν = ūk - β/k",
                    "B": "ν = ūk + βk",
                    "C": "ν = -ūk + β/k²"
                },
                "ans": "A",
                "win": "Dispersion relation unlocked! ν = ūk - β/k.",
                "loss": "Divide νk - ūk² + β = 0 by k to get ν = ūk - β/k.",
                "recap": "νk - ūk² + β = 0  ==>  ν = ūk - β/k"
            },
            {
                "prompt": "Compute the zonal phase speed (c = ν/k) and zonal group velocity (c_gx = ∂ν/∂k):",
                "given": "ν = ūk - β/k",
                "opts": {
                    "A": "c = ū - β/k²  (westward w.r.t. ū)  and  c_gx = ū + β/k²  (eastward energy propagation!)",
                    "B": "c = ū + β/k²  and  c_gx = ū - β/k²",
                    "C": "c = ū - β/k   and  c_gx = ū - β/k"
                },
                "ans": "A",
                "win": "VICTORY ROYALE! Phase propagates west w.r.t. ū while group velocity carries energy eastward!",
                "loss": "c = ν/k = ū - β/k², while ∂/∂k(ūk - βk^-1) = ū + β/k².",
                "recap": "c = ν/k = ū - β/k²;   c_gx = ∂ν/∂k = ū + β/k²"
            }
        ]
        self.run_derivation_chain(
            "Barotropic Rossby Wave Frequency, Phase Speed & Group Velocity",
            rossby_steps,
            pts_per_step=4,
            topic="Rossby Wave Dispersion Derivation"
        )

        # --- 5B: Kelvin Waves (8 pts) ---
        q5b_pool = [
            {
                "q": "[5b] What conditions are needed for a Kelvin wave, and how does its cross-boundary structure behave?",
                "opts": {
                    "A": "Needs a lateral boundary or equator (f = 0); amplitude is maximum at the boundary and decays exponentially away from it (varies with y).",
                    "B": "Needs strong vertical wind shear; amplitude grows exponentially away from the boundary.",
                    "C": "Needs f = constant everywhere; purely sinusoidal in y with constant amplitude."
                },
                "ans": "A",
                "win": "Chug Jug consumed! Kelvin waves are trapped along a boundary/equator with exponential decay away from it.",
                "loss": "Kelvin waves require a boundary (or f = 0 equator) and decay exponentially in y away from the boundary."
            },
            {
                "q": "[5b] In which direction do Equatorial Kelvin waves propagate along the equator (f = 0)?",
                "opts": {
                    "A": "Strictly eastward (c = +sqrt(g H_e)), playing a key role in El Niño onset.",
                    "B": "Strictly westward, like long Rossby waves.",
                    "C": "Purely meridionally from pole to pole."
                },
                "ans": "A",
                "win": "Mega ENSO unlocked! Equatorial Kelvin waves propagate eastward and carry warm water anomalies across the Pacific.",
                "loss": "Equatorial Kelvin waves propagate strictly eastward!"
            }
        ]
        pick_5b = random.choice(q5b_pool)
        print("\n" + pick_5b["q"])
        for k, v in pick_5b["opts"].items():
            print(f"  {k}) {v}")
        if self.get_choice("Build structure", ["A", "B", "C"]) == pick_5b["ans"]:
            self.heal_or_bonus(8, pick_5b["win"])
        else:
            self.take_damage(15, pick_5b["loss"], "Kelvin Waves")

    # =========================================================================
    # STAGE 6: FINAL BOSS — STARCRAFT / HALO (Instability Criteria & Wildcard)
    # =========================================================================
    def stage_6_boss_starcraft(self):
        self.print_header("FINAL BOSS: STARCRAFT / HALO — INSTABILITY & WILDCARD (15 PTS)")
        self.slow_print("The Zerg Overmind unleashes a barotropic jet shear profile Ū(y) on a β-plane!")

        q6a_pool = [
            {
                "q": "[6a] According to Rayleigh-Kuo and Fjørtoft's criteria, what is required for barotropic instability of a zonal jet Ū(y) on a β-plane?",
                "opts": {
                    "A": "β - d²Ū/dy² must change sign inside the domain, AND (β - d²Ū/dy²)(Ū - U_s) > 0 somewhere in the domain.",
                    "B": "β - d²Ū/dy² must be strictly positive everywhere.",
                    "C": "Static stability N² must be negative while dŪ/dy = 0."
                },
                "ans": "A",
                "win": "CRITICAL HIT! Both the vorticity gradient sign change and Fjørtoft's correlation condition hold.",
                "loss": "Both Rayleigh-Kuo (β - U_yy changes sign) and Fjørtoft ((β - U_yy)(U - U_s) > 0) are necessary!"
            },
            {
                "q": "[6a] How does the β-effect affect an eastward point jet vs. a westward point jet (Holton Fig. 6.8)?",
                "opts": {
                    "A": "An eastward point jet can be stabilized if β is large enough; a westward point jet is destabilized because β - U_yy < 0 at the jet core and > 0 elsewhere.",
                    "B": "β stabilizes westward jets and destabilizes all eastward jets.",
                    "C": "β has zero impact on barotropic instability."
                },
                "ans": "A",
                "win": "YAMATO CANNON DIRECT HIT! β can stabilize mid-latitude eastward jets if large enough, while destabilizing westward point jets.",
                "loss": "Check Holton p. 261: β destabilizes a westward point jet (U(y) = -1 - |y|) and can stabilize eastward jets."
            }
        ]
        pick_6a = random.choice(q6a_pool)
        print("\n" + pick_6a["q"])
        for k, v in pick_6a["opts"].items():
            print(f"  {k}) {v}")
        if self.get_choice("Fire Yamato Cannon", ["A", "B", "C"]) == pick_6a["ans"]:
            self.heal_or_bonus(10, pick_6a["win"])
        else:
            self.take_damage(20, pick_6a["loss"], "Rayleigh & Fjørtoft Instability Criteria")

        print("\n[6b] BONUS WILDCARD (5 pts): List one thing you learned in AtSc 505 (or a Dino / Taco Bell crossover fact):")
        bonus_note = input("> ").strip()
        if len(bonus_note) > 2:
            self.heal_or_bonus(5, f"Full credit! '{bonus_note}' (+5 pts!)")
        else:
            self.heal_or_bonus(2, "Short and sweet! (+2 pts)")

    # =========================================================================
    # MAIN GAME LOOP
    # =========================================================================
    def run(self):
        print("\n" + "*" * 72)
        print("   ATSC 505: ATMOSPHERIC DYNAMICS — STEP-BY-STEP BOSS RUSH EXAM (v3)")
        print("   Battlefield | Overwatch | Mortal Kombat | Warzone | Fortnite | Halo")
        print("*" * 72)
        self.slow_print("Interactive step-by-step derivations + randomized problems. Survive all 6 stages!\n")

        self.stage_1_battlefield()
        self.stage_2_overwatch()
        self.stage_3_mortal_kombat()
        self.stage_4_cod_warzone()
        self.stage_5_fortnite()
        self.stage_6_boss_starcraft()

        if self.score >= 90:
            self.rank = "Grandmaster Synoptic Dynamicist (S-Rank)"
        elif self.score >= 80:
            self.rank = "Quasi-Geostrophic Champion (A-Rank)"
        elif self.score >= 70:
            self.rank = "Rossby Wave Ranger (B-Rank)"
        else:
            self.rank = "Vorticity Apprentice (Review Needed)"

        self.print_header("VICTORY! FINAL EXAM BOSS RUSH COMPLETE")
        print(f"  Final Exam Score : {self.score} / {self.total_possible}")
        print(f"  Remaining HP     : {self.hp} / {self.max_hp}")
        print(f"  Unlocked Title   : {self.rank}")
        if self.missed_topics:
            print("  Topics to Drill  :", ", ".join(set(self.missed_topics)))
        print("=" * 72)

        again = input("\nPlay another round with freshly cycled questions? (Y/N): ").strip().upper()
        if again == "Y":
            self.reset_run()
            self.run()

if __name__ == "__main__":
    game = AtSc505Game()
    game.run()