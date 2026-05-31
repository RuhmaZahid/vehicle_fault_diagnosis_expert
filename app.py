from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, filedialog

import customtkinter as ctk

from expert_system.inference_engine import InferenceEngine
from expert_system.knowledge_base import SYMPTOMS, RULES
from test_scenarios import TEST_SCENARIOS


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class VehicleDiagnosisApp(ctk.CTk):
    """
    Final light professional GUI.
    Fixes:
    - Light color theme
    - No hidden symptom text
    - Complete 0, 1, 2, 3 scale display
    - Wider slider section
    - Professional dashboard layout
    """

    def __init__(self):
        super().__init__()

        self.title("Vehicle Fault Diagnosis Expert System")
        self.geometry("1650x930")
        self.minsize(1450, 850)

        self.engine = InferenceEngine()
        self.symptom_vars = {}
        self.results = []
        self.last_report = "No report generated yet. Go to Symptom Input and click Diagnose Fault."
        self.active_view = "symptoms"

        self.bg = "#f5f8ff"
        self.card = "#ffffff"
        self.soft = "#f8fbff"
        self.row_alt = "#f3f7fc"
        self.border = "#d7e2f0"
        self.text = "#0f172a"
        self.muted = "#64748b"
        self.primary = "#0b6bff"
        self.primary_dark = "#0054d6"
        self.success = "#16a34a"

        self.configure(fg_color=self.bg)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main()
        self.show_symptom_view()

    # ==================== MAIN LAYOUT ====================

    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color=self.card)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(12, weight=1)

        ctk.CTkLabel(
            self.sidebar,
            text="🚗⚙️",
            font=ctk.CTkFont(size=54, weight="bold"),
            text_color=self.primary,
        ).grid(row=0, column=0, padx=20, pady=(28, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="Vehicle Fault\nDiagnosis Expert System",
            font=ctk.CTkFont(size=19, weight="bold"),
            text_color=self.text,
            justify="center",
        ).grid(row=1, column=0, padx=20, pady=(0, 24))

        self._nav_button("🏠  Dashboard", self.show_symptom_view, 2)
        self._nav_button("🩺  Symptom Input", self.show_symptom_view, 3, active=True)
        self._nav_button("📊  Diagnosis Results", self.show_result_view, 4)
        self._nav_button("📋  Rule Viewer", self.show_rules_view, 5)
        self._nav_button("🧪  Test Scenarios", self.show_tests_view, 6)
        self._nav_button("ℹ️  About", self.show_about_view, 7)

        ctk.CTkFrame(self.sidebar, height=2, fg_color="#eef2f7").grid(
            row=8, column=0, padx=22, pady=18, sticky="ew"
        )

        ctk.CTkButton(
            self.sidebar,
            text="Diagnose Fault",
            height=44,
            corner_radius=12,
            fg_color=self.primary,
            hover_color=self.primary_dark,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.diagnose,
        ).grid(row=9, column=0, padx=18, pady=6, sticky="ew")

        ctk.CTkButton(
            self.sidebar,
            text="Reset All",
            height=42,
            corner_radius=12,
            fg_color="#ffffff",
            hover_color="#eff6ff",
            text_color=self.text,
            border_width=1,
            border_color=self.border,
            command=self.clear_inputs,
        ).grid(row=10, column=0, padx=18, pady=6, sticky="ew")

        self.scenario_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=["Load Scenario"] + list(TEST_SCENARIOS.keys()),
            command=self.load_scenario,
            height=38,
            corner_radius=12,
            fg_color=self.primary,
            button_color=self.primary_dark,
        )
        self.scenario_menu.grid(row=11, column=0, padx=18, pady=8, sticky="ew")

        about = ctk.CTkFrame(
            self.sidebar,
            fg_color=self.soft,
            corner_radius=14,
            border_width=1,
            border_color=self.border,
        )
        about.grid(row=12, column=0, padx=16, pady=(12, 20), sticky="sew")
        ctk.CTkLabel(
            about,
            text="About System",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=self.primary,
        ).pack(anchor="w", padx=14, pady=(12, 4))
        ctk.CTkLabel(
            about,
            text="AI expert system for\nvehicle fault diagnosis\nusing rule-based\nreasoning.",
            font=ctk.CTkFont(size=12),
            text_color=self.text,
            justify="left",
        ).pack(anchor="w", padx=14, pady=(0, 10))
        ctk.CTkLabel(
            about,
            text=f"Rules: {len(RULES)}",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=self.success,
        ).pack(anchor="w", padx=14, pady=(0, 12))

    def _nav_button(self, text, command, row, active=False):
        ctk.CTkButton(
            self.sidebar,
            text=text,
            height=44,
            corner_radius=12,
            anchor="w",
            fg_color=self.primary if active else "#ffffff",
            hover_color=self.primary_dark if active else "#eff6ff",
            text_color="#ffffff" if active else self.text,
            font=ctk.CTkFont(size=14),
            command=command,
        ).grid(row=row, column=0, padx=16, pady=5, sticky="ew")

    def _build_main(self):
        self.main = ctk.CTkFrame(self, corner_radius=0, fg_color=self.bg)
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(1, weight=1)

        self.header = ctk.CTkFrame(
            self.main,
            fg_color=self.card,
            corner_radius=16,
            border_width=1,
            border_color=self.border,
        )
        self.header.grid(row=0, column=0, sticky="ew", padx=18, pady=(16, 10))
        self.header.grid_columnconfigure(0, weight=1)

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Symptom Input",
            font=ctk.CTkFont(size=29, weight="bold"),
            text_color=self.text,
        )
        self.page_title.grid(row=0, column=0, padx=26, pady=(18, 4), sticky="w")

        self.page_subtitle = ctk.CTkLabel(
            self.header,
            text="Select symptoms and set their severity levels",
            font=ctk.CTkFont(size=14),
            text_color=self.muted,
        )
        self.page_subtitle.grid(row=1, column=0, padx=26, pady=(0, 18), sticky="w")

        ctk.CTkLabel(
            self.header,
            text=datetime.now().strftime("%d %b %Y  |  %I:%M %p"),
            font=ctk.CTkFont(size=13),
            text_color=self.text,
        ).grid(row=0, column=1, padx=(10, 26), pady=(18, 4), sticky="e")

        self.content = ctk.CTkFrame(self.main, fg_color=self.bg)
        self.content.grid(row=1, column=0, sticky="nsew", padx=18, pady=(0, 16))
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

    def _clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _set_header(self, title, subtitle):
        self.page_title.configure(text=title)
        self.page_subtitle.configure(text=subtitle)

    def _card(self, parent):
        return ctk.CTkFrame(
            parent,
            fg_color=self.card,
            corner_radius=16,
            border_width=1,
            border_color=self.border,
        )

    # ==================== SYMPTOM VIEW ====================

    def show_symptom_view(self):
        self.active_view = "symptoms"
        self._clear_content()
        self._set_header("Symptom Input", "Select symptoms and set their severity levels")

        wrapper = ctk.CTkFrame(self.content, fg_color=self.bg)
        wrapper.grid(row=0, column=0, sticky="nsew")
        wrapper.grid_columnconfigure(0, weight=5)
        wrapper.grid_columnconfigure(1, weight=2)
        wrapper.grid_rowconfigure(0, weight=1)
        wrapper.grid_rowconfigure(1, weight=0)

        left = self._card(wrapper)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        left.grid_rowconfigure(1, weight=1)
        left.grid_columnconfigure(0, weight=1)

        head = ctk.CTkFrame(left, fg_color=self.card)
        head.grid(row=0, column=0, sticky="ew", padx=22, pady=(16, 8))
        head.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            head,
            text="▦  Select Symptoms",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color=self.primary,
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            head,
            text="Severity Scale: 0 None  •  1 Mild  •  2 Moderate  •  3 Severe",
            font=ctk.CTkFont(size=13),
            text_color=self.muted,
        ).grid(row=0, column=1, sticky="e")

        scroll = ctk.CTkScrollableFrame(left, fg_color=self.card)
        scroll.grid(row=1, column=0, padx=14, pady=(0, 12), sticky="nsew")
        scroll.grid_columnconfigure(0, weight=1)

        self._create_symptom_sections(scroll)

        right = self._card(wrapper)
        right.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        right.grid_rowconfigure(1, weight=1)
        right.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            right,
            text="Diagnosis Preview",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color=self.text,
        ).grid(row=0, column=0, padx=22, pady=(18, 8), sticky="w")

        self.output = ctk.CTkTextbox(
            right,
            wrap="word",
            fg_color="#fbfdff",
            text_color=self.text,
            border_width=1,
            border_color=self.border,
            font=ctk.CTkFont(size=13),
        )
        self.output.grid(row=1, column=0, padx=18, pady=(0, 14), sticky="nsew")
        self._write_output(
            "Welcome to Vehicle Fault Diagnosis Expert System.\n\n"
            "Steps:\n"
            "1. Select symptoms from the left side.\n"
            "2. Set severity from 0 to 3.\n"
            "3. Click Diagnose Fault.\n\n"
            "The result will show diagnosis, confidence, fired rules, explanation, and recommendation."
        )

        bottom = ctk.CTkFrame(
            wrapper,
            fg_color=self.card,
            corner_radius=16,
            border_width=1,
            border_color=self.border,
        )
        bottom.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        bottom.grid_columnconfigure(0, weight=1)

        ctk.CTkButton(
            bottom,
            text="⟳  Reset All",
            width=180,
            height=44,
            corner_radius=12,
            fg_color="#ffffff",
            hover_color="#eff6ff",
            border_width=1,
            border_color="#b8c5d6",
            text_color=self.text,
            font=ctk.CTkFont(size=14),
            command=self.clear_inputs,
        ).grid(row=0, column=0, padx=24, pady=14, sticky="w")

        ctk.CTkButton(
            bottom,
            text="🩺  Diagnose Fault",
            width=220,
            height=44,
            corner_radius=12,
            fg_color=self.primary,
            hover_color=self.primary_dark,
            text_color="#ffffff",
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.diagnose,
        ).grid(row=0, column=1, padx=24, pady=14, sticky="e")

    def _create_symptom_sections(self, parent):
        descriptions = {
            "no_crank": "No response when key is turned",
            "slow_crank": "Slow engine turnover",
            "clicking_sound": "Clicking sound when starting",
            "single_click": "One click sound from engine",
            "intermittent_start": "Starts occasionally",
            "hard_start": "Difficult to start engine",
            "dim_lights": "Lights are dim or weak",
            "normal_lights": "Headlights appear normal",
            "no_dashboard_lights": "No dashboard response",
            "battery_warning_light": "Battery light appears",
            "squealing_belt": "Belt squealing noise",
            "rough_idle": "Engine shakes at idle",
            "misfire": "Engine misfires",
            "poor_acceleration": "Slow throttle response",
            "loss_of_power": "Power drops while driving",
            "engine_stalls": "Engine turns off unexpectedly",
            "stall_at_idle": "Engine stops at idle",
            "check_engine_light": "Warning light is on",
            "high_fuel_consumption": "Consumes more fuel",
            "poor_fuel_economy": "Mileage is reduced",
            "engine_knocking": "Knocking sound from engine",
            "engine_noise": "Unusual engine noise",
            "hissing_sound": "Air leak sound",
            "oil_warning_light": "Oil warning light is on",
            "overheating": "Temperature is too high",
            "overheating_in_traffic": "Heats up in traffic",
            "normal_on_highway": "Normal at highway speed",
            "coolant_warning": "Coolant warning appears",
            "coolant_leak": "Visible coolant leak",
            "coolant_loss": "Coolant level drops",
            "steam_from_engine": "Steam from engine bay",
            "white_smoke": "White smoke from exhaust",
            "blue_smoke": "Blue smoke from exhaust",
            "black_smoke": "Black smoke from exhaust",
            "sweet_smell": "Sweet coolant smell",
            "heater_not_working": "Cabin heater weak",
            "grinding_noise": "Grinding sound",
            "brake_squeal": "High pitch brake sound",
            "long_braking_distance": "Car takes longer to stop",
            "soft_brake_pedal": "Brake pedal feels soft",
            "brake_warning_light": "Brake warning is on",
            "brake_vibration": "Vibration during braking",
            "steering_shake_braking": "Steering shakes on braking",
            "abs_light": "ABS warning is on",
            "car_pulls_one_side": "Vehicle drifts left/right",
            "steering_loose": "Steering feels loose",
            "clunking_noise": "Clunking over bumps",
        }

        category_icons = {
            "Starting & Battery": "🔋",
            "Engine Performance": "⚙️",
            "Cooling & Smoke": "🌡️",
            "Brakes & Steering": "🛞",
            "Transmission & Wheels": "⚙️",
            "Exhaust, AC & Other": "❄️",
        }

        row = 0
        for category, symptoms in SYMPTOMS.items():
            section = ctk.CTkFrame(
                parent,
                fg_color="#ffffff",
                corner_radius=14,
                border_width=1,
                border_color=self.border,
            )
            section.grid(row=row, column=0, padx=4, pady=(8, 14), sticky="ew")
            section.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                section,
                text=f"{category_icons.get(category, '▸')}  {category}",
                font=ctk.CTkFont(size=17, weight="bold"),
                text_color=self.primary,
            ).grid(row=0, column=0, padx=18, pady=(14, 8), sticky="w")

            list_frame = ctk.CTkFrame(section, fg_color="#ffffff")
            list_frame.grid(row=1, column=0, padx=12, pady=(0, 14), sticky="ew")
            list_frame.grid_columnconfigure(0, weight=1)

            for i, (key, label) in enumerate(symptoms):
                row_color = self.row_alt if i % 2 == 0 else "#ffffff"

                rf = ctk.CTkFrame(list_frame, fg_color=row_color, corner_radius=10)
                rf.grid(row=i, column=0, sticky="ew", pady=4)
                rf.grid_columnconfigure(0, weight=1)
                rf.grid_columnconfigure(1, minsize=70)

                # Top line: full symptom text and description
                info = ctk.CTkFrame(rf, fg_color=row_color)
                info.grid(row=0, column=0, sticky="ew", padx=16, pady=(10, 2))
                info.grid_columnconfigure(0, weight=1)
                info.grid_columnconfigure(1, weight=1)

                ctk.CTkLabel(
                    info,
                    text=label,
                    anchor="w",
                    font=ctk.CTkFont(size=14, weight="bold"),
                    text_color=self.text,
                    wraplength=360,
                ).grid(row=0, column=0, sticky="w", padx=(0, 16))

                ctk.CTkLabel(
                    info,
                    text=descriptions.get(key, "Set severity according to observation"),
                    anchor="w",
                    font=ctk.CTkFont(size=12),
                    text_color=self.muted,
                    wraplength=360,
                ).grid(row=0, column=1, sticky="w")

                if key not in self.symptom_vars:
                    self.symptom_vars[key] = tk.IntVar(value=0)

                # Bottom line: complete severity scale and slider, always full width
                scale_area = ctk.CTkFrame(rf, fg_color=row_color)
                scale_area.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 12))
                scale_area.grid_columnconfigure(0, weight=1)

                marks = ctk.CTkFrame(scale_area, fg_color=row_color)
                marks.grid(row=0, column=0, sticky="ew", padx=28)
                for mark in range(4):
                    marks.grid_columnconfigure(mark, weight=1, uniform="severity_marks")
                    ctk.CTkLabel(
                        marks,
                        text=str(mark),
                        font=ctk.CTkFont(size=12, weight="bold"),
                        text_color=self.text,
                    ).grid(row=0, column=mark, sticky="ew")

                ctk.CTkSlider(
                    scale_area,
                    from_=0,
                    to=3,
                    number_of_steps=3,
                    variable=self.symptom_vars[key],
                    progress_color=self.primary,
                    button_color=self.primary,
                    button_hover_color=self.primary_dark,
                    width=520,
                ).grid(row=1, column=0, sticky="ew", padx=34, pady=(0, 2))

                value_box = ctk.CTkFrame(
                    rf,
                    fg_color="#ffffff",
                    corner_radius=10,
                    border_width=1,
                    border_color="#cbd5e1",
                    width=58,
                    height=42,
                )
                value_box.grid(row=0, column=1, rowspan=2, padx=(8, 16), pady=12, sticky="e")
                value_box.grid_propagate(False)

                ctk.CTkLabel(
                    value_box,
                    textvariable=self.symptom_vars[key],
                    font=ctk.CTkFont(size=15, weight="bold"),
                    text_color=self.text,
                ).place(relx=0.5, rely=0.5, anchor="center")

            row += 1

    # ==================== OTHER VIEWS ====================

    def show_result_view(self):
        self.active_view = "results"
        self._clear_content()
        self._set_header("Diagnosis Results", "View generated diagnosis, explanation, and recommendations")

        card = self._card(self.content)
        card.grid(row=0, column=0, sticky="nsew")
        card.grid_rowconfigure(1, weight=1)
        card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            card,
            text="Diagnosis Report",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.text,
        ).grid(row=0, column=0, padx=22, pady=(20, 8), sticky="w")

        self.output = ctk.CTkTextbox(
            card,
            wrap="word",
            fg_color="#fbfdff",
            text_color=self.text,
            border_width=1,
            border_color=self.border,
            font=ctk.CTkFont(size=13),
        )
        self.output.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self._write_output(self.last_report)

    def show_rules_view(self):
        self.active_view = "rules"
        self._clear_content()
        self._set_header("Rule Viewer", "Search and view all expert system rules")

        card = self._card(self.content)
        card.grid(row=0, column=0, sticky="nsew")
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        top = ctk.CTkFrame(card, fg_color=self.card)
        top.grid(row=0, column=0, sticky="ew", padx=20, pady=(18, 10))
        top.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            top,
            text=f"Total Rules: {len(RULES)}",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=self.primary,
        ).grid(row=0, column=0, sticky="w")

        self.rule_search = ctk.CTkEntry(top, placeholder_text="Search rule, category, diagnosis...")
        self.rule_search.grid(row=0, column=1, padx=12, sticky="ew")

        ctk.CTkButton(top, text="Search", width=90, command=self.refresh_rules).grid(row=0, column=2)
        ctk.CTkButton(
            top,
            text="Show All",
            width=90,
            fg_color="#64748b",
            command=self.clear_rule_search,
        ).grid(row=0, column=3, padx=(8, 0))

        self.rules_text = ctk.CTkTextbox(
            card,
            wrap="word",
            fg_color="#fbfdff",
            text_color=self.text,
            border_width=1,
            border_color=self.border,
            font=ctk.CTkFont(size=13),
        )
        self.rules_text.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.refresh_rules()

    def refresh_rules(self):
        query = self.rule_search.get().strip().lower() if hasattr(self, "rule_search") else ""
        lines = []
        for rule in RULES:
            conditions = ", ".join(f"{k} >= {v}" for k, v in rule.conditions.items())
            block = (
                f"{rule.rule_id} | {rule.category} | {rule.diagnosis}\n"
                f"IF: {conditions}\n"
                f"THEN: {rule.diagnosis}\n"
                f"Confidence: {int(rule.confidence * 100)}% | Priority: {rule.priority}\n"
                f"Explanation: {rule.explanation}\n"
                f"Recommendation: {rule.recommendation}\n"
                f"{'-' * 90}\n"
            )
            if not query or query in block.lower():
                lines.append(block)

        self.rules_text.configure(state="normal")
        self.rules_text.delete("1.0", "end")
        self.rules_text.insert("end", "\n".join(lines) if lines else "No matching rule found.")
        self.rules_text.configure(state="disabled")

    def clear_rule_search(self):
        self.rule_search.delete(0, "end")
        self.refresh_rules()

    def show_tests_view(self):
        self.active_view = "tests"
        self._clear_content()
        self._set_header("Test Scenarios", "Built-in cases for validating the expert system")

        card = self._card(self.content)
        card.grid(row=0, column=0, sticky="nsew")
        card.grid_rowconfigure(1, weight=1)
        card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            card,
            text="Testing Results",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color=self.text,
        ).grid(row=0, column=0, padx=22, pady=(20, 8), sticky="w")

        text = ctk.CTkTextbox(
            card,
            wrap="word",
            fg_color="#fbfdff",
            text_color=self.text,
            border_width=1,
            border_color=self.border,
            font=ctk.CTkFont(size=13),
        )
        text.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")

        engine = InferenceEngine()
        passed = 0
        output = ["TEST SCENARIOS", "=" * 70]
        for name, scenario in TEST_SCENARIOS.items():
            results = engine.diagnose(scenario["facts"])
            top = results[0].diagnosis if results else "No diagnosis"
            expected = scenario["expected"]
            status = "PASS" if top == expected else "CHECK"
            if status == "PASS":
                passed += 1
            output.extend([
                f"\nScenario: {name}",
                f"Expected: {expected}",
                f"System Result: {top}",
                f"Status: {status}",
                "-" * 70
            ])
        output.append(f"\nPassed: {passed}/{len(TEST_SCENARIOS)}")
        text.insert("end", "\n".join(output))
        text.configure(state="disabled")

    def show_about_view(self):
        self.active_view = "about"
        self._clear_content()
        self._set_header("About Project", "AI concepts and project structure")

        card = self._card(self.content)
        card.grid(row=0, column=0, sticky="nsew")
        card.grid_rowconfigure(0, weight=1)
        card.grid_columnconfigure(0, weight=1)

        text = ctk.CTkTextbox(
            card,
            wrap="word",
            fg_color="#fbfdff",
            text_color=self.text,
            border_width=1,
            border_color=self.border,
            font=ctk.CTkFont(size=14),
        )
        text.grid(row=0, column=0, padx=22, pady=22, sticky="nsew")
        text.insert(
            "end",
            "Vehicle Fault Diagnosis Expert System\n\n"
            "AI Concepts Used:\n"
            "• Knowledge Base\n"
            "• Rule-Based Reasoning\n"
            "• Forward Chaining\n"
            "• Certainty Factors\n"
            "• Conflict Resolution\n"
            "• Explainable AI\n"
            "• GUI-based Decision Support System\n\n"
            "Important Files:\n"
            "• gui/app.py - Professional light GUI\n"
            "• expert_system/knowledge_base.py - Rules\n"
            "• expert_system/inference_engine.py - Inference logic\n"
            "• test_scenarios.py - Test cases\n"
        )
        text.configure(state="disabled")

    # ==================== DIAGNOSIS LOGIC ====================

    def collect_facts(self):
        return {key: var.get() for key, var in self.symptom_vars.items() if var.get() > 0}

    def diagnose(self):
        facts = self.collect_facts()
        if not facts:
            messagebox.showwarning("No Symptoms", "Please select at least one symptom severity.")
            return

        self.results = self.engine.diagnose(facts)

        if self.active_view not in ("symptoms", "results"):
            self.show_symptom_view()

        lines = []
        lines.append("VEHICLE FAULT DIAGNOSIS REPORT")
        lines.append("=" * 60)
        lines.append(f"Date/Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append(f"Selected Symptoms: {len(facts)}")
        lines.append(f"Rules Fired: {len(self.engine.fired_rules)}")
        lines.append("")

        if not self.results:
            lines.append("No strong diagnosis found.")
            lines.append("Recommendation: Add more symptoms or consult a mechanic.")
            self.last_report = "\n".join(lines)
            self._write_output(self.last_report)
            return

        for index, result in enumerate(self.results[:6], start=1):
            lines.append(f"{index}. {result.diagnosis.upper()}")
            lines.append(f"Category: {result.category}")
            lines.append(f"Confidence: {result.confidence}%")
            lines.append(f"Matched Rules: {', '.join(r.rule_id for r in result.matched_rules)}")
            lines.append("")
            lines.append("Explanation:")
            for explanation in result.explanation:
                lines.append(f"  • {explanation}")
            lines.append("")
            lines.append("Recommended Action:")
            for recommendation in result.recommendation:
                lines.append(f"  • {recommendation}")
            lines.append("")
            lines.append("-" * 60)
            lines.append("")

        lines.append("Conflict Resolution Strategy:")
        lines.append("Results are ranked by confidence score, then safety priority, then number of matched rules.")

        self.last_report = "\n".join(lines)
        self._write_output(self.last_report)
        messagebox.showinfo("Diagnosis Complete", f"Top diagnosis: {self.results[0].diagnosis}")

    def clear_inputs(self):
        for var in self.symptom_vars.values():
            var.set(0)
        self.scenario_menu.set("Load Scenario")
        if hasattr(self, "output"):
            self._write_output("Inputs cleared. Select symptoms and diagnose again.")

    def load_scenario(self, scenario_name):
        if scenario_name == "Load Scenario":
            return

        if self.active_view != "symptoms":
            self.show_symptom_view()

        for var in self.symptom_vars.values():
            var.set(0)

        scenario = TEST_SCENARIOS[scenario_name]
        for symptom, severity in scenario["facts"].items():
            if symptom in self.symptom_vars:
                self.symptom_vars[symptom].set(severity)

        self._write_output(
            f"Loaded Scenario: {scenario_name}\n"
            f"Expected Diagnosis: {scenario['expected']}\n\n"
            "Click Diagnose Fault to run this case."
        )

    def save_report(self):
        if not hasattr(self, "output"):
            messagebox.showinfo("No Report", "Generate a diagnosis report first.")
            return

        report = self.output.get("1.0", "end").strip()
        if not report:
            messagebox.showinfo("No Report", "There is no report to save.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Report", "*.txt"), ("All Files", "*.*")],
            initialfile="vehicle_fault_report.txt",
        )
        if file_path:
            Path(file_path).write_text(report, encoding="utf-8")
            messagebox.showinfo("Saved", "Diagnosis report saved successfully.")

    def _write_output(self, text):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("end", text)
        self.output.configure(state="disabled")
