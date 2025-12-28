# QUICK START GUIDE
# Linnea Moritz Portfolio Analysis System

## 🚀 IMMEDIATE EXECUTION

### Step 1: Install Dependencies
```bash
cd /path/to/moritz_portfolio_project
pip install -r requirements.txt
```

### Step 2: Run Initial Extraction & Analysis
```bash
python extract_portfolio.py https://linneamoritz.com
```

**What this does:**
- Scrapes all products from your Shopify store
- Downloads all primary images to `moritz_portfolio/` folder
- Analyzes tags, descriptions, pricing
- Categorizes into 4 series + identifies anchor gaps
- Outputs complete analysis to terminal
- Saves data to `portfolio_data.json`

**Time to complete:** 2-5 minutes depending on internet speed

---

### Step 3: Run Advanced Analysis (Optional)
```bash
python advanced_analysis.py
```

**What this does:**
- Deep color palette analysis
- Geometric complexity matrix
- Subject matter breakdown
- Identifies series archetypes (best examples)
- Exports categorized collections to JSON
- Generates detailed anchor specifications

**Outputs:**
- `categorized_collections.json` - All pieces organized by series
- `anchor_specifications.json` - Technical specs for new paintings

**Time to complete:** <1 minute

---

## 📊 UNDERSTANDING YOUR RESULTS

### Terminal Output Sections

1. **Tag Analysis** - Shows your most common themes/motifs
2. **Complexity Analysis** - Identifies minimalist vs narrative works
3. **Price Stratification** - Maps your pricing structure
4. **Proposed Collections** - The 4-series framework
5. **Anchor Gaps** - Technical specs for 3 missing bridge pieces

### JSON Files Created

**portfolio_data.json** - Complete dataset
```json
{
  "title": "Your Painting Title",
  "handle": "your-painting-title",
  "description": "Full description...",
  "tags": ["cubism", "portrait", "blue"],
  "price": 35000.00,
  "images": ["https://..."],
  "image_local_path": "moritz_portfolio/your-painting-title.jpg"
}
```

**categorized_collections.json** - Organized by series
```json
{
  "series_1_foundation": [...],
  "series_2_spatial": [...],
  "series_3_temporal": [...],
  "series_4_narratives": [...],
  "uncategorized": [...]
}
```

**anchor_specifications.json** - Painting blueprints
```json
{
  "anchor_1_geometric_escalation": {
    "purpose": "...",
    "geometric_planes": "3-4",
    "price_sek": 25000,
    ...
  }
}
```

---

## 🎯 YOUR STRATEGIC NEXT STEPS

### Immediate (This Week)
1. ✅ Run the extraction script
2. ✅ Review the 4-series categorization
3. ✅ Manually adjust any misplaced works in `categorized_collections.json`
4. ✅ Study the 3 anchor specifications

### Short-term (This Month)
5. Create the 3 anchor paintings using the technical specs
6. Photograph and add anchors to Shopify
7. Create Shopify collections for each series
8. Write collection descriptions using analysis insights

### Medium-term (Next 3 Months)
9. Launch Series 1 (Foundation) - build momentum
10. Release Anchor 1 - introduce complexity progression
11. Release Anchor 2 - demonstrate chromatic range
12. Marketing: Position each release as developmental milestone

### Long-term (6-12 Months)
13. Release Anchor 3 - prime market for narratives
14. Launch Series 4 (Narratives) to institutional collectors
15. Document the entire progression as case study
16. Use framework for future work categorization

---

## 💡 TROUBLESHOOTING

**Problem: "No products found"**
- Check store URL (should be: https://linneamoritz.com)
- Verify products are published on Shopify
- Try accessing https://linneamoritz.com/products.json in browser

**Problem: "Image download failed"**
- Check internet connection
- Some images may have CDN restrictions (non-critical)
- Script continues even if individual images fail

**Problem: "Categorization seems off"**
- This is expected - automated analysis is starting point
- Open `categorized_collections.json` and manually adjust
- The system learns from your tags/descriptions - improve these for future runs

**Problem: "Not enough pieces in a series"**
- Some series may be underrepresented in current work
- This reveals gaps in your portfolio - strategic insight
- Plan future work to balance the series

---

## 🔄 RE-RUNNING ANALYSIS

### After Adding New Work
```bash
# Full re-extraction
python extract_portfolio.py https://linneamoritz.com

# Advanced analysis only
python advanced_analysis.py
```

### After Manual Edits to JSON
```bash
# Just re-run advanced analysis
python advanced_analysis.py
```

---

## 📁 FILE STRUCTURE REFERENCE

```
moritz_portfolio_project/
│
├── extract_portfolio.py          # Main extraction & analysis
├── advanced_analysis.py           # Deep curation tools
├── requirements.txt               # Dependencies
├── README.md                      # Full documentation
├── QUICKSTART.md                  # This file
│
├── portfolio_data.json            # [GENERATED] Complete dataset
├── categorized_collections.json   # [GENERATED] Organized series
├── anchor_specifications.json     # [GENERATED] Painting specs
│
└── moritz_portfolio/              # [GENERATED] Downloaded images
    ├── painting-1.jpg
    ├── painting-2.jpg
    └── ...
```

---

## 🎨 PHILOSOPHY

This isn't a categorization tool. It's a strategic synthesis system that reveals the intellectual progression already present in your work. The "red thread" isn't imposed - it's discovered through analysis of your existing patterns.

The goal: Transform 50 individual inventory items into a coherent artistic evolution that justifies premium positioning and creates anticipation for each new release.

---

**Questions or issues?**
Review the full README.md for detailed explanations of each analysis component.
