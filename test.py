import time
from formulas_generator import LClausalFormGenerator


def test_multiple_configurations():
    """
    Run multiple tests with varying n and m values and print statistics
    """
    print("\n" + "=" * 80)
    print("RUNNING MULTIPLE TEST CONFIGURATIONS")
    print("=" * 80 + "\n")

    configurations = [
        (10, 5, 3),
        (30, 5, 3),
        (50, 5, 3),
        (200, 5, 3),
        (500, 4, 3),
        (500, 3, 3),
        (1000, 3, 3),
        (1000, 3, 3),
    ]

    results = []
    total_time = 0
    successful_tests = 0

    print(f"{'Config':<12} {'n':<5} {'m':<5} {'k':<5} {'Time (s)':<12} {'Status':<15}")
    print("-" * 80)
    success = 0

    for idx, (n, m, k) in enumerate(configurations, 1):
        try:
            start_time = time.time()
            gen = LClausalFormGenerator(n=n, m=m, k=k)
            formula = gen.gen_L_formula()
            status = gen.solve(debug=False)

            if status == "SAT":
                success += 1
            elapsed_time = time.time() - start_time

            results.append(
                {"n": n, "m": m, "k": k, "time": elapsed_time, "success": True}
            )
            successful_tests += 1
            total_time += elapsed_time

            print(
                f"Test {idx:<6} {n:<5} {m:<5} {k:<5} {elapsed_time:<12.4f} {'Success':<15}"
            )

        except Exception as e:
            elapsed_time = time.time() - start_time
            results.append(
                {"n": n, "m": m, "k": k, "time": elapsed_time, "success": False}
            )
            total_time += elapsed_time

            print(
                f"Test {idx:<6} {n:<5} {m:<5} {k:<5} {elapsed_time:<12.4f} {'Failed':<15}"
            )

    print("\n" + "=" * 80)
    print("STATISTICS")
    print("=" * 80)
    print(f"Total Tests:          {len(configurations)}")
    print(f"Successful Tests:     {successful_tests}")
    print(f"Failed Tests:         {len(configurations) - successful_tests}")
    print(f"Success Rate:         {100 * success / len(configurations):.1f}%")
    print(f"Total Time:           {total_time:.4f}s")
    print(f"Average Time:         {total_time / len(configurations):.4f}s")

    if results:
        times = [r["time"] for r in results]
        print(f"Min Time:             {min(times):.4f}s")
        print(f"Max Time:             {max(times):.4f}s")

    print("=" * 80 + "\n")


if __name__ == "__main__":
    test_multiple_configurations()
