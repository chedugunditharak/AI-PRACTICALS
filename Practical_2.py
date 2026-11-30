    print("-" * 90)
    for r in results:
        route = " -> ".join(r["path"]) if r["path"] else "--"
        print(f"{r['name']:<8} {route:<55} {r['hops']:>4} {r['cost']:>6} {r['explored']:>8}")

    print("\n" + "=" * 70)
    print("  DLS WATER TANK EXAMPLE (Depth-Limited Search with Signal)")
    print("=" * 70)
    print("Problem: Measure exactly 4 litres using 5L (Tank A) and 3L (Tank B) tanks.")
    print("Signals: GREEN (Target Reached), AMBER (Water Valve Flow), RED (Limit/Full)\n")
    found = dls_water_tank(6)
    if found:
        states, actions = found
        print("DLS Action Plan with Telemetry Signals:")
        for i, act in enumerate(actions, 1):
            a_vol, b_vol = states[i][0], states[i][1]
            if a_vol == 4:
                sig = "[SIGNAL: GREEN - TARGET 4L ACHIEVED]"
            elif a_vol == 5 or b_vol == 3:
                sig = "[SIGNAL: RED - HIGH CAPACITY ALERT]"
            else:
                sig = "[SIGNAL: AMBER - VALVE ACTIVE]"
            print(f"  Step {i}: {act:<22} -> A={a_vol}L/5L, B={b_vol}L/3L  {sig}")
        print(f"\nFinal State: Tank A = {states[-1][0]}L, Tank B = {states[-1][1]}L.")
        print("Success: Target volume measured using Depth-Limited Search valve sequence.")
    else:
        print("No solution within depth limit.")


if __name__ == "__main__":
    main()
