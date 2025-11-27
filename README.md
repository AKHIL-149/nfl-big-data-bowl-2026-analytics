# NFL Big Data Bowl 2026 - Receiver Performance Analysis

Analysis of receiver movement and positioning during pass plays using NFL tracking data. This project was developed for the NFL Big Data Bowl 2026 Analytics Competition (University Track).

## Project Overview

This analysis examines what makes pass plays successful by focusing on the 2-3 second window when the ball is in the air. I developed custom metrics to quantify receiver performance and identified which factors most strongly predict completion success.

**Key Finding:** Separation at the catch point (r=0.68) is a much stronger predictor of completion success than receiver speed (r=0.18), suggesting intelligent positioning matters more than raw athleticism.

## Dataset

- **18,009 plays** from all 18 weeks of the 2023 NFL regular season
- **5.4 million tracking records** at 10Hz sampling rate
- **349 games** analyzed
- Data includes position (x,y), speed, acceleration, and orientation for every player

## Analysis Approach

### Custom Metrics Developed

1. **Route Efficiency Score** - Measures how directly receivers move toward the catch point
   - Formula: Straight-line distance / Actual distance traveled (0-1 scale)

2. **Ball Tracking Accuracy** - Quantifies how well receivers adjust to the ball's trajectory
   - Formula: Distance closed / Initial distance to ball (0-1 scale)

3. **Separation at Catch Point** - Space between receiver and nearest defender (yards)

### Statistical Methods

- Pearson correlation analysis for metric relationships
- Grouped aggregations for coverage types, route types, and teams
- Minimum sample size thresholds (n ≥ 50) for reliability

## Key Findings

### 1. Separation Predicts Success
- High separation (>6 yards): 78.5% completion rate
- Low separation (<2 yards): 52.1% completion rate
- 26.4 percentage point difference

### 2. Man Coverage Beats Zone
- Most effective: Cover 2 Man (55.7% completion allowed)
- Least effective: Cover 2 Zone (72.4% completion allowed)
- 16.7% spread between best and worst schemes

### 3. Route Type Matters
- Highest success: FLAT (83.2%), SCREEN (82.9%)
- Lowest success: GO (42.2%), WHEEL (47.1%)
- Short routes significantly more reliable than deep

### 4. Speed vs Positioning
- Speed correlation with completion: r = 0.18 (weak)
- Separation correlation: r = 0.68 (strong)
- Positioning beats athleticism

### 5. Team Performance
- Top offenses: PHI (71.7%), SF (71.3%), DAL (69.9%)
- Top defenses: CLE (59.0%), NO (59.7%), NYJ (60.3%)

## Project Structure

```
nfl_competition_analytics/
├── 01_data_exploration.ipynb           # Initial data analysis
├── 02_player_movement_analysis.ipynb   # Trajectory analysis
├── 03_metric_development.ipynb         # Custom metric creation
├── 04_broadcast_visualizations.ipynb   # Advanced visualizations
├── 05_competition_submission.ipynb     # Submission framework
├── 06_full_dataset_analysis.ipynb      # Complete analysis (18 weeks)
├── utils_data_loader.ipynb             # Data loading utilities
├── KAGGLE_WRITEUP_DRAFT.md             # Competition submission writeup
├── verify_writeup_accuracy.py          # Data verification script
├── requirements.txt                    # Python dependencies
└── train/                              # Raw tracking data (not included)
```

## Notebooks

### Core Analysis
- **01_data_exploration.ipynb** - Initial exploration of tracking data and play metadata
- **02_player_movement_analysis.ipynb** - Player trajectory visualization and movement patterns
- **03_metric_development.ipynb** - Development and validation of custom performance metrics
- **06_full_dataset_analysis.ipynb** - Comprehensive analysis across all 18 weeks

### Visualizations & Tools
- **04_broadcast_visualizations.ipynb** - Heat maps, animations, and broadcast-ready visuals
- **05_competition_submission.ipynb** - Framework for competition submission development
- **utils_data_loader.ipynb** - Reusable data loading and preprocessing functions

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Launch Jupyter
jupyter notebook

# Start with 01_data_exploration.ipynb or jump to 06_full_dataset_analysis.ipynb
```

## Dependencies

- Python 3.8+
- pandas, numpy - Data manipulation
- matplotlib, seaborn - Visualization
- scipy - Statistical analysis
- jupyter - Notebook environment

## Results

The complete analysis generated:
- 3 publication-quality figures
- 5 CSV files with detailed findings
- Player rankings for 755 receivers
- Coverage effectiveness analysis (8 schemes)
- Route type analysis (12 route types)
- Team performance rankings (all 32 teams)

## Methodology Highlights

**Data Quality**
- Only analyzed plays with complete tracking data
- Set minimum sample sizes for statistical reliability
- Verified all statistics against source data

**Analysis Scope**
- Focused on "ball in air" phase to isolate receiver/defender movement
- Controlled for quarterback accuracy by examining positioning independently
- Analyzed all pass types (complete, incomplete, defended)

**Limitations**
- Cannot fully separate QB influence on outcomes
- Limited sample sizes for some coverage types
- Did not control for weather or game situation

## Competition Details

- **Event:** NFL Big Data Bowl 2026
- **Track:** University Track
- **Deadline:** December 17, 2025
- **Dataset:** 2023 NFL Regular Season
- **Prize:** $9,000 per finalist (3 finalists)

## Future Work

- Incorporate QB throw characteristics (velocity, accuracy, trajectory)
- Build predictive model for real-time catch probability
- Extend analysis to post-catch yards after catch (YAC)
- Compare performance across weather conditions
- Analyze playoff vs regular season differences

## Contact

This project was developed as an individual submission for the NFL Big Data Bowl 2026 Analytics Competition.

## License

This project uses data provided by the NFL Big Data Bowl 2026 competition. Analysis code and methodology are original work.
