from expert_system.inference_engine import InferenceEngine
from test_scenarios import TEST_SCENARIOS


def run_all_tests():
    engine = InferenceEngine()
    passed = 0

    print("Vehicle Fault Diagnosis Expert System - Test Cases")
    print("=" * 60)

    for name, scenario in TEST_SCENARIOS.items():
        results = engine.diagnose(scenario["facts"])
        top = results[0].diagnosis if results else "No diagnosis"
        expected = scenario["expected"]
        status = "PASS" if top == expected else "CHECK"

        if status == "PASS":
            passed += 1

        print(f"\nScenario: {name}")
        print(f"Expected: {expected}")
        print(f"Top Result: {top}")
        print(f"Status: {status}")

    print("\n" + "=" * 60)
    print(f"Passed: {passed}/{len(TEST_SCENARIOS)}")


if __name__ == "__main__":
    run_all_tests()
