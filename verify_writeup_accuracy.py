#!/usr/bin/env python3
"""
Verification script to ensure writeup numbers match analysis results.
Run this before submission to catch any data entry errors.
"""

import pandas as pd
import sys

def verify_coverage_data():
    """Verify coverage scheme statistics"""
    print("=" * 60)
    print("VERIFYING COVERAGE SCHEME DATA")
    print("=" * 60)

    coverage = pd.read_csv('results_coverage_analysis.csv')

    # Check most effective (lowest completion)
    best = coverage.nsmallest(2, 'completion_rate')
    print("\nMost Effective Coverage Schemes (writeup says):")
    print("  COVER_2_MAN: 55.7% (849 plays)")
    print("  COVER_1_MAN: 57.7% (10,968 plays)")
    print("\nActual data:")
    for _, row in best.iterrows():
        comp_pct = row['completion_rate'] * 100
        print(f"  {row['team_coverage_type']}: {comp_pct:.1f}% ({int(row['plays'])} plays)")

    # Check least effective (highest completion)
    worst = coverage.nlargest(2, 'completion_rate')
    print("\nLeast Effective Coverage Schemes (writeup says):")
    print("  COVER_2_ZONE: 72.4% (5,523 plays)")
    print("  COVER_4_ZONE: 68.1% (7,697 plays)")
    print("\nActual data:")
    for _, row in worst.iterrows():
        comp_pct = row['completion_rate'] * 100
        print(f"  {row['team_coverage_type']}: {comp_pct:.1f}% ({int(row['plays'])} plays)")

    # Calculate spread
    spread = (coverage['completion_rate'].max() - coverage['completion_rate'].min()) * 100
    print(f"\nSpread (writeup says 16.7%): {spread:.1f}%")
    print("✓ PASS" if abs(spread - 16.7) < 0.5 else "✗ FAIL")

def verify_route_data():
    """Verify route type statistics"""
    print("\n" + "=" * 60)
    print("VERIFYING ROUTE TYPE DATA")
    print("=" * 60)

    routes = pd.read_csv('results_route_analysis.csv')

    # Check highest completion routes
    best = routes.nlargest(2, 'completion_rate')
    print("\nHighest Completion Routes (writeup says):")
    print("  FLAT: 83.2%, efficiency 0.903 (4,209 plays)")
    print("  SCREEN: 82.9%, efficiency 0.833 (580 plays)")
    print("\nActual data:")
    for _, row in best.iterrows():
        comp_pct = row['completion_rate'] * 100
        print(f"  {row['route_of_targeted_receiver']}: {comp_pct:.1f}%, efficiency {row['route_eff']:.3f} ({int(row['plays'])} plays)")

    # Check lowest completion routes
    worst = routes.nsmallest(2, 'completion_rate')
    print("\nLowest Completion Routes (writeup says):")
    print("  GO: 42.2%, efficiency 0.930 (5,479 plays)")
    print("  WHEEL: 47.1%, efficiency 0.915 (312 plays)")
    print("\nActual data:")
    for _, row in worst.iterrows():
        comp_pct = row['completion_rate'] * 100
        print(f"  {row['route_of_targeted_receiver']}: {comp_pct:.1f}%, efficiency {row['route_eff']:.3f} ({int(row['plays'])} plays)")

def verify_team_data():
    """Verify team performance statistics"""
    print("\n" + "=" * 60)
    print("VERIFYING TEAM PERFORMANCE DATA")
    print("=" * 60)

    offense = pd.read_csv('results_offense_performance.csv')
    defense = pd.read_csv('results_defense_performance.csv')

    # Check top offenses
    top_off = offense.nlargest(3, 'completion_rate')
    print("\nTop 3 Offenses (writeup says):")
    print("  PHI: 71.7% (1,377 passes)")
    print("  SF: 71.3% (1,415 passes)")
    print("  DAL: 69.9% (1,642 passes)")
    print("\nActual data:")
    for _, row in top_off.iterrows():
        comp_pct = row['completion_rate'] * 100
        print(f"  {row['possession_team']}: {comp_pct:.1f}% ({int(row['passes'])} passes)")

    # Check top defenses
    top_def = defense.nsmallest(3, 'completion_rate_allowed')
    print("\nTop 3 Defenses (writeup says):")
    print("  CLE: 59.0% allowed (1,222 passes)")
    print("  NO: 59.7% allowed (1,525 passes)")
    print("  NYJ: 60.3% allowed (1,276 passes)")
    print("\nActual data:")
    for _, row in top_def.iterrows():
        comp_pct = row['completion_rate_allowed'] * 100
        print(f"  {row['defensive_team']}: {comp_pct:.1f}% ({int(row['passes_against'])} passes)")

def verify_player_data():
    """Verify top player statistics"""
    print("\n" + "=" * 60)
    print("VERIFYING PLAYER RANKINGS DATA")
    print("=" * 60)

    players = pd.read_csv('results_player_rankings.csv')

    # Check top 5 by composite score
    top5 = players.nlargest(5, 'composite_score')
    print("\nTop 5 Players by Composite Score (writeup says):")
    print("  1. Marquise Goodwin - 1.70")
    print("  2. DeAndre Hopkins - 1.23")
    print("  3. Mike Evans - 1.13")
    print("  4. Brandin Cooks - 1.11")
    print("  5. Allen Robinson - 1.11")
    print("\nActual data:")
    for i, (_, row) in enumerate(top5.iterrows(), 1):
        print(f"  {i}. {row['player_name']} - {row['composite_score']:.2f}")

    # Check individual metric leaders
    print("\nIndividual Metric Leaders (writeup says):")
    print("  Route Efficiency: Marquise Goodwin (0.976)")
    print("  Ball Tracking: Ameer Abdullah (0.694)")
    print("  Average Speed: Marquise Goodwin (5.21)")

    max_eff = players.loc[players['route_eff'].idxmax()]
    max_track = players.loc[players['ball_track'].idxmax()]
    max_speed = players.loc[players['avg_speed'].idxmax()]

    print("\nActual data:")
    print(f"  Route Efficiency: {max_eff['player_name']} ({max_eff['route_eff']:.3f})")
    print(f"  Ball Tracking: {max_track['player_name']} ({max_track['ball_track']:.3f})")
    print(f"  Average Speed: {max_speed['player_name']} ({max_speed['avg_speed']:.2f})")

def verify_dataset_stats():
    """Verify overall dataset statistics"""
    print("\n" + "=" * 60)
    print("VERIFYING DATASET STATISTICS")
    print("=" * 60)

    supp = pd.read_csv('supplementary_data.csv')

    total_plays = len(supp)
    print(f"\nTotal plays (writeup says 18,009): {total_plays:,}")
    print("✓ PASS" if total_plays == 18009 else "✗ FAIL")

    # Count games (unique game_id)
    total_games = supp['game_id'].nunique()
    print(f"Total games (writeup says 272): {total_games}")
    print("✓ PASS" if total_games == 272 else "✗ FAIL")

    print("\nTracking records (writeup says ~5.4 million):")
    print("  Note: Verify by checking train/*.csv file sizes")

def main():
    """Run all verification checks"""
    print("\n" + "=" * 60)
    print("WRITEUP ACCURACY VERIFICATION")
    print("Comparing writeup claims against actual analysis results")
    print("=" * 60)

    try:
        verify_dataset_stats()
        verify_coverage_data()
        verify_route_data()
        verify_team_data()
        verify_player_data()

        print("\n" + "=" * 60)
        print("VERIFICATION COMPLETE")
        print("=" * 60)
        print("\nReview all sections above for any discrepancies.")
        print("If numbers match, your writeup is accurate! ✓")
        print("\nIf you see any mismatches, update KAGGLE_WRITEUP_DRAFT.md")
        print("=" * 60 + "\n")

    except FileNotFoundError as e:
        print(f"\n✗ ERROR: Could not find file: {e}")
        print("Make sure you're running this from the project directory.")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
