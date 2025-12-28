# Linnea Moritz Portfolio Analysis System

## Overview
This tool extracts and analyzes your Shopify portfolio to transform 50+ individual paintings into a coherent curatorial framework of 4-5 collections, identifying the "red thread" that connects commercial work to complex narratives.

## Purpose
Move from "inventory management" to "life's work" by:
- Categorizing works into distinct thematic collections
- Identifying visual and conceptual progressions
- Pinpointing gaps where new "anchor" pieces are needed
- Creating a strategic release roadmap

## Installation

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install requests
```

### 2. Verify Setup
```bash
python extract_portfolio.py --help
```

## Usage

### Basic Execution
```bash
python extract_portfolio.py https://linneamoritz.com
```

This will:
1. Extract all product data from your Shopify store
2. Download primary images for each painting
3. Analyze tags, descriptions, and pricing
4. Generate 4 collection categories + identify anchor gaps
5. Save results to `portfolio_data.json`

### What Gets Created

**Directory Structure:**
```
moritz_portfolio_project/
├── extract_portfolio.py          # Main analysis script
├── portfolio_data.json            # Complete metadata for all works
├── moritz_portfolio/              # Downloaded images
│   ├── painting-handle-1.jpg
│   ├── painting-handle-2.jpg
│   └── ...
├── requirements.txt
└── README.md
```

**Output Files:**
- `portfolio_data.json`: Complete structured data including titles, descriptions, tags, prices, and image paths
- `moritz_portfolio/*.jpg`: Local copies of all painting images

## Analysis Framework

The system categorizes your work into 5 strategic collections:

### Series 1: The Foundation
- **Role**: Commercial entry points
- **Characteristics**: Minimalist figures, high-contrast, flat backgrounds
- **Market Position**: Accessible pricing (<15,000 SEK)
- **Buyer Profile**: New collectors, design-focused buyers

### Series 2: Spatial Studies
- **Role**: Environmental deconstruction
- **Characteristics**: Focus on interiors, architectural fragmentation
- **Market Position**: Mid-range positioning
- **Buyer Profile**: Architecture enthusiasts, spatial theory collectors

### Series 3: Temporal Shift
- **Role**: Movement through fragmented time
- **Characteristics**: Multiple perspectives, temporal layering, gestural
- **Market Position**: Premium positioning
- **Buyer Profile**: Collectors understanding cubist theory

### Series 4: The Narratives
- **Role**: Life's work - complex multi-layered stories
- **Characteristics**: Maximum geometric complexity, deep conceptual layering
- **Market Position**: Highest value (>35,000 SEK)
- **Buyer Profile**: Institutional, serious collectors

### The Anchors: Bridge Pieces
- **Role**: Connect Foundation aesthetic to Narratives complexity
- **Purpose**: Create visual ladder of progression
- **Status**: TO BE CREATED - system identifies 3 specific gaps

## Understanding the Analysis

### Tag Analysis
Identifies recurring motifs across your portfolio:
- Color theory patterns
- Subject matter clusters
- Geometric approaches
- Thematic threads

### Complexity Scoring
Analyzes description length and detail as proxy for conceptual density:
- **High complexity**: Detailed descriptions, multiple narrative layers
- **Low complexity**: Brief descriptions, focused compositions

### Price Stratification
Maps your pricing structure to identify:
- Market positioning of different work types
- Value perception gaps
- Pricing opportunities for new anchor pieces

### Gap Identification
The system identifies 3 specific "Anchor" pieces needed:

1. **The Geometric Escalation**: Bridges flat minimalism to multi-plane work
2. **The Chromatic Bridge**: Transitions limited palette to full color complexity  
3. **The Narrative Primer**: Introduces story elements without overwhelming complexity

## Interpreting Results

### Terminal Output
The script provides real-time analysis including:
- Total pieces analyzed
- Most common tags and themes
- Complexity rankings (most/least detailed)
- Price distribution
- Collection assignments
- Technical specs for missing anchor pieces

### JSON Data Structure
```json
{
  "title": "Painting Title",
  "handle": "painting-title",
  "description": "<p>Full HTML description...</p>",
  "tags": ["cubism", "portrait", "blue"],
  "price": 35000.00,
  "images": ["https://cdn.shopify.com/..."],
  "image_local_path": "moritz_portfolio/painting-title.jpg"
}
```

## Next Steps After Analysis

1. **Review Categorization**
   - Open `portfolio_data.json`
   - Verify automated categorization
   - Manually adjust if needed

2. **Create Anchor Pieces**
   - Use technical specs provided in output
   - Paint the 3 identified bridge works
   - Photograph and add to Shopify

3. **Curate Collections**
   - Create Shopify collections matching the 4 series
   - Add anchor pieces to appropriate series
   - Write collection descriptions using analysis insights

4. **Strategic Release**
   - Launch Series 1 (Foundation) first - build momentum
   - Release Anchors sequentially - elevate perception
   - Reserve Series 4 (Narratives) for institutional outreach

## Advanced Usage

### Re-analyze Existing Data
If you've already extracted data and just want to re-run analysis:
```python
from extract_portfolio import MoritzPortfolioAnalyzer

analyzer = MoritzPortfolioAnalyzer('https://linneamoritz.com')
analyzer.analyze_portfolio()  # Loads from portfolio_data.json
```

### Custom Analysis
Modify the `_generate_collections()` method to adjust:
- Complexity thresholds
- Price tier boundaries
- Keyword matching for spatial/temporal categories
- Number of collections

## Technical Notes

### Shopify API Limits
- The script uses the public JSON endpoint (no API key required)
- Limit of 250 products per request (sufficient for current portfolio)
- If you exceed 250 pieces, pagination logic would be needed

### Image Download
- Downloads only the primary image per product
- Saves as JPG regardless of original format
- Filename uses Shopify handle for consistency

### Error Handling
- Network errors are caught and reported
- Failed image downloads don't stop the process
- Missing data fields are handled gracefully

## Troubleshooting

**"No products found"**
- Verify store URL is correct
- Check if products are published
- Ensure /products.json endpoint is accessible

**Image download fails**
- Check internet connection
- Verify image URLs are valid
- Some Shopify CDN restrictions may apply

**Analysis seems incorrect**
- Review tag consistency in Shopify
- Check description detail levels
- Verify pricing data is current

## Philosophy

This tool embodies your approach to technical projects: it's not about the code, it's about creating a system that transforms creative output into strategic intellectual property. The goal is to shift from "I have 50 paintings to sell" to "I have a cohesive artistic evolution to release systematically."

The curatorial framework isn't imposed externally - it emerges from the actual patterns in your work, identified through data analysis. This is your existing syntax, just made visible.

---

**Created for**: Linnea Moritz  
**Purpose**: Portfolio strategy synthesis  
**Approach**: Data-driven curation
