# Quick Start Guide

## Installation (5 minutes)

### Step 1: Install Python Dependencies
Open terminal/command prompt and run:
```bash
pip install matplotlib networkx
```

### Step 2: Verify Files
Ensure you have these files in your folder:
- `drone_delivery_optimizer.py` (main program)
- `distances.csv` (distance data)
- `README.md` (full documentation)
- `DOCUMENTATION.md` (algorithm details)
- `requirements.txt` (dependencies)

## Running the Application

### Windows
1. Open Command Prompt or PowerShell
2. Navigate to the project folder:
   ```bash
   cd C:\WORK\UNI\COM648
   ```
3. Run:
   ```bash
   python drone_delivery_optimizer.py
   ```

### Alternative: Double-click
- Simply double-click `drone_delivery_optimizer.py`
- (Python must be installed and in PATH)

## Basic Usage

### Test 1: Simple Shortest Path (2 minutes)
1. Application opens with `distances.csv` loaded
2. Select **Start Zone**: A
3. Select **End Zone**: Z
4. Click **"Find Shortest Path"**
5. ✅ You should see:
   - Red path on visualization
   - Route in output log
   - Distance in results summary

### Test 2: Multi-Stop Route (3 minutes)
1. Select **Start Zone**: A
2. Click **"Add Waypoint"**
3. Select waypoint: C
4. Click **"Add Waypoint"** again
5. Select waypoint: I
6. Select **End Zone**: B
7. Click **"Find Shortest Path"**
8. ✅ You should see complete route through all points

### Test 3: TSP Solution (5 minutes)
1. Click **"Solve TSP (Christofides)"**
2. Watch the output log show 6 algorithm steps:
   - Step 1: Creating MST
   - Step 2: Finding odd vertices
   - Step 3: Finding matching
   - Step 4: Creating multigraph
   - Step 5: Finding Eulerian circuit
   - Step 6: Converting to Hamiltonian
3. ✅ You should see:
   - Complete tour visiting all 26 zones
   - Total distance (approximately 350-450 units)
   - Visualization with:
     * Blue dashed lines (MST)
     * Green dotted lines (Matching)
     * Red solid lines (Final tour)
     * Yellow nodes (Odd degree vertices)

## Understanding Results

### Distance Units
- **1 unit = 100 meters**
- Example: 50 units = 5,000 meters = 5 km

### Visualization Colors
| Color | Meaning |
|-------|---------|
| 🟢 Green node | Start point |
| 🔴 Red node | End point |
| 🟠 Orange nodes | Path nodes |
| 🟡 Yellow nodes | Odd degree vertices (TSP) |
| 🔵 Blue dashed | MST edges (TSP) |
| 🟢 Green dotted | Matching edges (TSP) |
| 🔴 Red solid | Final route |

## Common Issues

### Issue: "Module not found: matplotlib"
**Solution:**
```bash
pip install matplotlib networkx
```

### Issue: "No default distances.csv found"
**Solution:** 
- Click "Load CSV File"
- Select the `distances.csv` file manually

### Issue: Visualization not showing
**Solution:**
- Ensure matplotlib backend is working
- Try closing and reopening the application

### Issue: "No valid path found"
**Solution:**
- Check that start and end zones are different
- Verify graph data is loaded correctly

## Testing Your Submission

### Pre-Submission Checklist
- [ ] All files in one folder
- [ ] Application runs without errors
- [ ] Can load CSV file
- [ ] Shortest path works
- [ ] TSP solver works
- [ ] Visualization displays
- [ ] All code is commented
- [ ] README.md is complete

### What to Submit
1. **Create a ZIP file** containing:
   - `drone_delivery_optimizer.py`
   - `distances.csv`
   - `README.md`
   - `DOCUMENTATION.md`
   - `requirements.txt`
   - `QUICK_START.md` (this file)

2. **Verify ZIP contents:**
   - Extract to a new folder
   - Test that it runs
   - Check all documentation is included

3. **Submit via Turnitin** on Moodle before 23:59, Dec 12, 2025

## Getting Help

### Module Support
- **Module Leader:** Dr. Adam T. Knowles
- **Location:** COM648 VLE/Moodle pages
- **Contact:** Via email or Microsoft Teams

### Before Asking for Help
1. Check this Quick Start Guide
2. Read error messages in output log
3. Verify Python and libraries are installed
4. Try restarting the application

## Advanced Features

### Loading Different Data
1. Click **"Load CSV File"** or **"Load JSON File"**
2. Select your custom distance matrix
3. All dropdowns update automatically

### Saving Current Graph
1. Make any modifications (future feature)
2. Click **"Save to JSON"**
3. Choose location and filename

### Adding Multiple Waypoints
- Click **"Add Waypoint"** multiple times
- Each waypoint is visited in order
- Click **"Remove"** to delete a waypoint

## Expected Results

### For Provided Data (26 zones):

**Shortest Path Examples:**
- A → H: ~1 unit (100m) - they're adjacent
- A → Z: ~72 units (7.2km) - farther apart
- A → [C, I] → B: Multiple segments combined

**TSP Solution:**
- Tour length: Approximately 350-450 units
- All 26 zones visited exactly once
- Returns to starting point
- Solution within 1.5x of optimal (Christofides guarantee)

## Keyboard Shortcuts

- **Tab**: Navigate between fields
- **Enter**: Activate focused button
- **Escape**: Close dialogs

## Tips for Best Results

1. **Always load data first** - either auto-load or manual
2. **Select different start/end** - same node gives zero distance
3. **Add waypoints carefully** - order matters
4. **Watch output log** - shows algorithm progress
5. **Check visualization** - confirms route is correct

## Troubleshooting Steps

If something doesn't work:

1. **Close application completely**
2. **Check Python version**: `python --version` (should be 3.7+)
3. **Reinstall dependencies**:
   ```bash
   pip uninstall matplotlib networkx
   pip install matplotlib networkx
   ```
4. **Verify file integrity** - ensure CSV is not corrupted
5. **Try another Python environment** - create virtual env if needed

## Time Estimates

| Task | Time |
|------|------|
| Install dependencies | 5 min |
| First run | 2 min |
| Test shortest path | 2 min |
| Test multi-stop | 3 min |
| Test TSP | 5 min |
| Read documentation | 15 min |
| **Total** | **~30 min** |

## Next Steps

After testing the application:

1. **Read full documentation** in `README.md`
2. **Study algorithm details** in `DOCUMENTATION.md`
3. **Review code comments** in `drone_delivery_optimizer.py`
4. **Prepare for in-class demonstration**
5. **Fill in your team member information** in README.md

## In-Class Demonstration Preparation

Be ready to explain:
- How the graph data structure works
- How Dijkstra's algorithm finds shortest paths
- What the Christofides algorithm does (6 steps)
- Why MST + Matching creates Eulerian graph
- How to convert Eulerian to Hamiltonian circuit
- Time complexity of each algorithm
- Design decisions you made

## Success Criteria

You know it's working when:
- ✅ Application opens without errors
- ✅ Distance data loads (26 zones)
- ✅ Shortest path finds valid routes
- ✅ TSP shows complete tour of all zones
- ✅ Visualization displays correctly
- ✅ Output log shows algorithm steps
- ✅ All features accessible from GUI

---

**Good luck with your submission! 🚀**

For detailed information, see `README.md` and `DOCUMENTATION.md`.
