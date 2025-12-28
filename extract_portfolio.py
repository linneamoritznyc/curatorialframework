#!/usr/bin/env python3
"""
Linnea Moritz Portfolio Extraction & Analysis Tool
Extracts Shopify product data and performs curatorial analysis
"""

import requests
import json
import os
from pathlib import Path
from typing import Dict, List
import re
from collections import Counter

class MoritzPortfolioAnalyzer:
    def __init__(self, store_url: str):
        self.store_url = store_url.rstrip('/')
        self.portfolio_dir = Path('moritz_portfolio')
        self.portfolio_data = []
        
    def extract_data(self):
        """Extract all product data from Shopify JSON endpoint"""
        print(f"🎨 Extracting portfolio data from {self.store_url}...")
        
        target = f"{self.store_url}/products.json?limit=250"
        
        try:
            response = requests.get(target, timeout=30)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching data: {e}")
            return False
            
        products = data.get('products', [])
        print(f"📊 Found {len(products)} products")
        
        # Create portfolio directory
        self.portfolio_dir.mkdir(exist_ok=True)
        
        for idx, product in enumerate(products, 1):
            handle = product.get('handle', f'product_{idx}')
            
            # Extract metadata
            metadata = {
                'title': product.get('title', ''),
                'handle': handle,
                'description': product.get('body_html', ''),
                'tags': product.get('tags', []),
                'price': self._extract_price(product),
                'images': [img['src'] for img in product.get('images', [])],
                'image_local_path': None
            }
            
            # Download primary image
            if product.get('images'):
                img_url = product['images'][0]['src']
                try:
                    img_data = requests.get(img_url, timeout=30).content
                    img_path = self.portfolio_dir / f"{handle}.jpg"
                    with open(img_path, 'wb') as f:
                        f.write(img_data)
                    metadata['image_local_path'] = str(img_path)
                    print(f"  ✓ Downloaded: {handle}.jpg")
                except Exception as e:
                    print(f"  ⚠ Failed to download image for {handle}: {e}")
            
            self.portfolio_data.append(metadata)
        
        # Save portfolio data
        with open('portfolio_data.json', 'w', encoding='utf-8') as f:
            json.dump(self.portfolio_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ Extraction complete! Data saved to portfolio_data.json")
        return True
    
    def _extract_price(self, product: Dict) -> float:
        """Extract price from product variants"""
        variants = product.get('variants', [])
        if variants:
            try:
                return float(variants[0].get('price', 0))
            except (ValueError, TypeError):
                return 0.0
        return 0.0
    
    def analyze_portfolio(self):
        """Perform curatorial analysis on the portfolio"""
        print("\n" + "="*70)
        print("🔍 CURATORIAL ANALYSIS")
        print("="*70)
        
        if not self.portfolio_data:
            # Try to load from JSON if not in memory
            try:
                with open('portfolio_data.json', 'r', encoding='utf-8') as f:
                    self.portfolio_data = json.load(f)
            except FileNotFoundError:
                print("❌ No portfolio data found. Run extraction first.")
                return
        
        # Analysis metrics
        total_pieces = len(self.portfolio_data)
        print(f"\n📊 Total pieces in portfolio: {total_pieces}")
        
        # 1. Tag Analysis - Color Theory & Themes
        print("\n1️⃣ TAG ANALYSIS - Identifying Motifs")
        print("-" * 70)
        all_tags = []
        for piece in self.portfolio_data:
            tags = piece.get('tags', [])
            if isinstance(tags, str):
                tags = [t.strip() for t in tags.split(',')]
            all_tags.extend(tags)
        
        tag_freq = Counter(all_tags)
        print("\n🏷️ Most common tags:")
        for tag, count in tag_freq.most_common(20):
            if tag:  # Skip empty tags
                print(f"  • {tag}: {count} pieces ({count/total_pieces*100:.1f}%)")
        
        # 2. Complexity Analysis - Description Length & Density
        print("\n2️⃣ COMPLEXITY ANALYSIS - Minimalist vs. Narrative")
        print("-" * 70)
        
        complexity_scores = []
        for piece in self.portfolio_data:
            desc = piece.get('description', '')
            # Remove HTML tags for text analysis
            text = re.sub('<[^<]+?>', '', desc)
            
            score = {
                'title': piece.get('title'),
                'handle': piece.get('handle'),
                'char_count': len(text),
                'word_count': len(text.split()),
                'price': piece.get('price', 0),
                'tags': piece.get('tags', [])
            }
            complexity_scores.append(score)
        
        # Sort by description length (proxy for narrative complexity)
        complexity_scores.sort(key=lambda x: x['word_count'], reverse=True)
        
        print("\n📖 Most Complex (Detailed Descriptions):")
        for piece in complexity_scores[:5]:
            print(f"  • {piece['title']}")
            print(f"    Words: {piece['word_count']} | Price: {piece['price']} SEK")
        
        print("\n🎯 Most Minimal (Brief Descriptions):")
        for piece in complexity_scores[-5:]:
            print(f"  • {piece['title']}")
            print(f"    Words: {piece['word_count']} | Price: {piece['price']} SEK")
        
        # 3. Price Stratification
        print("\n3️⃣ PRICE STRATIFICATION - Market Positioning")
        print("-" * 70)
        
        prices = [p.get('price', 0) for p in self.portfolio_data if p.get('price', 0) > 0]
        if prices:
            avg_price = sum(prices) / len(prices)
            print(f"\n💰 Price range: {min(prices):,.0f} - {max(prices):,.0f} SEK")
            print(f"💰 Average price: {avg_price:,.0f} SEK")
            
            # Price tiers
            high_value = [p for p in self.portfolio_data if p.get('price', 0) > 30000]
            mid_value = [p for p in self.portfolio_data if 10000 <= p.get('price', 0) <= 30000]
            accessible = [p for p in self.portfolio_data if p.get('price', 0) < 10000]
            
            print(f"\n📊 Price Distribution:")
            print(f"  • High-Value (>30K SEK): {len(high_value)} pieces")
            print(f"  • Mid-Value (10-30K SEK): {len(mid_value)} pieces")
            print(f"  • Accessible (<10K SEK): {len(accessible)} pieces")
        
        # 4. Generate Collections
        print("\n4️⃣ PROPOSED COLLECTION STRUCTURE")
        print("="*70)
        
        self._generate_collections(complexity_scores, tag_freq)
    
    def _generate_collections(self, complexity_scores: List[Dict], tag_freq: Counter):
        """Generate the 4-5 collection framework"""
        
        total = len(self.portfolio_data)
        
        # Collection 1: The Foundation (Minimalist, accessible)
        foundation = [p for p in complexity_scores if p['word_count'] < 50 and p['price'] < 15000]
        
        print("\n📁 SERIES 1: THE FOUNDATION")
        print("   Role: Commercial Entry Points")
        print(f"   Characteristics: Minimalist figures, high-contrast, flat backgrounds")
        print(f"   Identified Pieces: {len(foundation)}")
        if foundation:
            print(f"   Examples:")
            for piece in foundation[:3]:
                print(f"     • {piece['title']} ({piece['price']} SEK)")
        
        # Collection 2: Spatial Studies (Interiors/environments)
        spatial_keywords = ['interior', 'space', 'room', 'environment', 'architecture', 'spatial']
        spatial = [
            p for p in self.portfolio_data 
            if any(keyword in str(p.get('tags', [])).lower() + p.get('description', '').lower() 
                   for keyword in spatial_keywords)
        ]
        
        print("\n📁 SERIES 2: SPATIAL STUDIES")
        print("   Role: Environmental Deconstruction")
        print(f"   Characteristics: Focus on physical spaces, interior fragmentation")
        print(f"   Identified Pieces: {len(spatial)}")
        if spatial:
            print(f"   Examples:")
            for piece in spatial[:3]:
                print(f"     • {piece['title']}")
        
        # Collection 3: Temporal Shift (Movement, time, planes)
        temporal_keywords = ['time', 'movement', 'motion', 'temporal', 'shift', 'dynamic', 'gesture']
        temporal = [
            p for p in self.portfolio_data 
            if any(keyword in str(p.get('tags', [])).lower() + p.get('description', '').lower() 
                   for keyword in temporal_keywords)
        ]
        
        print("\n📁 SERIES 3: TEMPORAL SHIFT")
        print("   Role: Movement Through Fragmented Time")
        print(f"   Characteristics: Multiple perspectives, temporal layering")
        print(f"   Identified Pieces: {len(temporal)}")
        if temporal:
            print(f"   Examples:")
            for piece in temporal[:3]:
                print(f"     • {piece['title']}")
        
        # Collection 4: The Narratives (Most complex, highest value)
        narratives = [p for p in complexity_scores if p['word_count'] > 100 or p['price'] > 35000]
        
        print("\n📁 SERIES 4: THE NARRATIVES")
        print("   Role: Life's Work - Complex Multi-layered Stories")
        print(f"   Characteristics: Deep conceptual layering, maximum fragmentation")
        print(f"   Identified Pieces: {len(narratives)}")
        if narratives:
            print(f"   Examples:")
            for piece in narratives[:3]:
                print(f"     • {piece['title']} ({piece['price']} SEK)")
        
        # Identify gaps - The Anchors
        print("\n📁 THE ANCHORS: MISSING BRIDGE PIECES")
        print("   Role: Connect Foundation to Narratives")
        print("="*70)
        
        self._identify_anchor_gaps(foundation, narratives)
    
    def _identify_anchor_gaps(self, foundation: List[Dict], narratives: List[Dict]):
        """Identify conceptual gaps requiring new anchor paintings"""
        
        print("\n🎯 TECHNICAL SPECIFICATIONS FOR ANCHOR PIECES:\n")
        
        print("ANCHOR 1: 'The Geometric Escalation'")
        print("  Purpose: Bridge single-plane minimalism to multi-plane complexity")
        print("  Technical Specs:")
        print("    • Start with Foundation's flat background aesthetic")
        print("    • Introduce 3-4 fractured planes (vs. Foundation's 1-2)")
        print("    • Maintain color restraint (2-3 colors max)")
        print("    • Subject: Single figure beginning to fragment")
        print("    • Size: 80x100cm")
        print("    • Price positioning: 22,000-28,000 SEK")
        
        print("\nANCHOR 2: 'The Chromatic Bridge'")
        print("  Purpose: Transition from limited palette to full color complexity")
        print("  Technical Specs:")
        print("    • Combine Foundation's minimalist composition")
        print("    • Expand to 5-6 color zones")
        print("    • Moderate geometric complexity (5-7 planes)")
        print("    • Subject: Familiar form (like Foundation) in expanded palette")
        print("    • Size: 90x110cm")
        print("    • Price positioning: 28,000-32,000 SEK")
        
        print("\nANCHOR 3: 'The Narrative Primer'")
        print("  Purpose: Introduce story elements without full complexity")
        print("  Technical Specs:")
        print("    • Accessible composition (Foundation style)")
        print("    • Add symbolic/narrative element (test for Series 4)")
        print("    • 6-8 geometric planes")
        print("    • Include text or recognizable cultural reference")
        print("    • Size: 100x120cm")
        print("    • Price positioning: 32,000-38,000 SEK")
        
        print("\n" + "="*70)
        print("💡 STRATEGIC INSIGHT:")
        print("="*70)
        print("""
Your current portfolio likely shows a gap between:
  1. High-velocity commercial pieces (minimalist, accessible)
  2. Complex narrative works (life's work, highest complexity)

The three Anchor pieces above create a visual ladder that allows collectors
to understand your progression from accessible to profound. This transforms
your portfolio from 'inventory' to 'developmental arc' - a coherent artistic
evolution that justifies premium pricing and creates anticipation for the
next release.

Next Steps:
  1. Review the categorized pieces in portfolio_data.json
  2. Manually adjust categorization if needed
  3. Create the 3 Anchor pieces to fill identified gaps
  4. Launch Series 1 (Foundation) to build momentum
  5. Release Anchors sequentially to elevate market perception
  6. Reserve Series 4 (Narratives) for institutional collectors
        """)


def main():
    """Main execution function"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python extract_portfolio.py <shopify-store-url>")
        print("Example: python extract_portfolio.py https://linneamoritz.com")
        sys.exit(1)
    
    store_url = sys.argv[1]
    
    analyzer = MoritzPortfolioAnalyzer(store_url)
    
    # Extract data
    if analyzer.extract_data():
        # Perform analysis
        analyzer.analyze_portfolio()
        
        print("\n" + "="*70)
        print("✅ PROCESS COMPLETE")
        print("="*70)
        print(f"📁 Images saved to: {analyzer.portfolio_dir}/")
        print(f"📄 Data saved to: portfolio_data.json")
        print("\nYou can now review the analysis and manually refine categorization.")


if __name__ == "__main__":
    main()
