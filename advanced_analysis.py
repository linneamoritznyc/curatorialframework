#!/usr/bin/env python3
"""
Advanced Portfolio Analysis - Post-Extraction Refinement
Deeper curatorial insights and manual categorization tools
"""

import json
from collections import defaultdict, Counter
from typing import List, Dict
import re


class AdvancedCurationalAnalysis:
    """Deep analysis tools for portfolio strategy refinement"""
    
    def __init__(self, json_path: str = 'portfolio_data.json'):
        with open(json_path, 'r', encoding='utf-8') as f:
            self.portfolio = json.load(f)
        
        self.color_keywords = {
            'warm': ['red', 'orange', 'yellow', 'warm', 'fire', 'gold', 'amber'],
            'cool': ['blue', 'green', 'cyan', 'teal', 'turquoise', 'cool', 'ice'],
            'neutral': ['black', 'white', 'grey', 'gray', 'beige', 'brown', 'neutral'],
            'vibrant': ['pink', 'purple', 'violet', 'magenta', 'neon', 'bright']
        }
        
        self.geometric_keywords = {
            'minimal': ['single', 'simple', 'flat', 'clean', 'minimal'],
            'moderate': ['fractured', 'layered', 'planes', 'geometric'],
            'complex': ['multiple', 'dense', 'intricate', 'complex', 'fragmented', 'cubist']
        }
        
        self.subject_keywords = {
            'figure': ['figure', 'body', 'human', 'portrait', 'person', 'woman', 'man'],
            'object': ['object', 'still life', 'butter', 'item', 'thing'],
            'space': ['interior', 'room', 'space', 'environment', 'architecture'],
            'abstract': ['abstract', 'conceptual', 'theoretical', 'idea']
        }
    
    def color_palette_analysis(self):
        """Analyze color palette distribution across portfolio"""
        print("\n" + "="*70)
        print("🎨 COLOR PALETTE ANALYSIS")
        print("="*70)
        
        palette_distribution = defaultdict(list)
        
        for piece in self.portfolio:
            tags_desc = (str(piece.get('tags', [])) + ' ' + 
                        piece.get('description', '')).lower()
            
            for palette, keywords in self.color_keywords.items():
                if any(kw in tags_desc for kw in keywords):
                    palette_distribution[palette].append({
                        'title': piece['title'],
                        'price': piece.get('price', 0),
                        'handle': piece['handle']
                    })
        
        for palette, pieces in palette_distribution.items():
            print(f"\n{palette.upper()} PALETTE ({len(pieces)} pieces):")
            avg_price = sum(p['price'] for p in pieces) / len(pieces) if pieces else 0
            print(f"  Average price: {avg_price:,.0f} SEK")
            print(f"  Examples:")
            for piece in pieces[:3]:
                print(f"    • {piece['title']} ({piece['price']} SEK)")
        
        return palette_distribution
    
    def geometric_complexity_matrix(self):
        """Map geometric complexity across pieces"""
        print("\n" + "="*70)
        print("📐 GEOMETRIC COMPLEXITY MATRIX")
        print("="*70)
        
        complexity_map = defaultdict(list)
        
        for piece in self.portfolio:
            tags_desc = (str(piece.get('tags', [])) + ' ' + 
                        piece.get('description', '')).lower()
            
            # Score geometric complexity
            score = 0
            level = 'minimal'
            
            for complexity, keywords in self.geometric_keywords.items():
                matches = sum(1 for kw in keywords if kw in tags_desc)
                if matches > score:
                    score = matches
                    level = complexity
            
            complexity_map[level].append({
                'title': piece['title'],
                'price': piece.get('price', 0),
                'handle': piece['handle']
            })
        
        for level in ['minimal', 'moderate', 'complex']:
            pieces = complexity_map[level]
            print(f"\n{level.upper()} COMPLEXITY ({len(pieces)} pieces):")
            if pieces:
                avg_price = sum(p['price'] for p in pieces) / len(pieces)
                print(f"  Average price: {avg_price:,.0f} SEK")
                print(f"  Examples:")
                for piece in pieces[:3]:
                    print(f"    • {piece['title']} ({piece['price']} SEK)")
        
        return complexity_map
    
    def subject_matter_breakdown(self):
        """Categorize by subject matter"""
        print("\n" + "="*70)
        print("🖼️ SUBJECT MATTER BREAKDOWN")
        print("="*70)
        
        subject_map = defaultdict(list)
        
        for piece in self.portfolio:
            tags_desc = (str(piece.get('tags', [])) + ' ' + 
                        piece.get('title', '') + ' ' +
                        piece.get('description', '')).lower()
            
            # Identify subject
            identified = False
            for subject, keywords in self.subject_keywords.items():
                if any(kw in tags_desc for kw in keywords):
                    subject_map[subject].append({
                        'title': piece['title'],
                        'price': piece.get('price', 0),
                        'handle': piece['handle']
                    })
                    identified = True
                    break
            
            if not identified:
                subject_map['uncategorized'].append({
                    'title': piece['title'],
                    'price': piece.get('price', 0),
                    'handle': piece['handle']
                })
        
        for subject, pieces in subject_map.items():
            print(f"\n{subject.upper()} ({len(pieces)} pieces):")
            if pieces:
                avg_price = sum(p['price'] for p in pieces) / len(pieces)
                print(f"  Average price: {avg_price:,.0f} SEK")
                print(f"  Price range: {min(p['price'] for p in pieces):,.0f} - {max(p['price'] for p in pieces):,.0f} SEK")
                print(f"  Examples:")
                for piece in pieces[:3]:
                    print(f"    • {piece['title']}")
        
        return subject_map
    
    def identify_series_archetypes(self):
        """Identify the clearest example of each series archetype"""
        print("\n" + "="*70)
        print("🎯 SERIES ARCHETYPES - Definitive Examples")
        print("="*70)
        
        # Foundation Archetype: Minimalist + Accessible price
        foundation_candidates = [
            p for p in self.portfolio 
            if p.get('price', 0) < 15000 and len(p.get('description', '')) < 500
        ]
        
        if foundation_candidates:
            foundation_candidates.sort(key=lambda x: x.get('price', 0), reverse=True)
            print("\n📁 SERIES 1 ARCHETYPE (The Foundation):")
            top = foundation_candidates[0]
            print(f"  Definitive Example: {top['title']}")
            print(f"  Price: {top.get('price', 0)} SEK")
            print(f"  Why: Highest-priced minimalist work - sets ceiling for accessible tier")
        
        # Narrative Archetype: Most complex + Highest price
        narrative_candidates = [
            p for p in self.portfolio 
            if p.get('price', 0) > 30000
        ]
        
        if narrative_candidates:
            narrative_candidates.sort(key=lambda x: len(x.get('description', '')), reverse=True)
            print("\n📁 SERIES 4 ARCHETYPE (The Narratives):")
            top = narrative_candidates[0]
            print(f"  Definitive Example: {top['title']}")
            print(f"  Price: {top.get('price', 0)} SEK")
            print(f"  Why: Most detailed description + premium pricing")
        
    def export_categorized_collections(self):
        """Export suggested collection assignments to JSON"""
        print("\n" + "="*70)
        print("💾 EXPORTING CATEGORIZED COLLECTIONS")
        print("="*70)
        
        collections = {
            'series_1_foundation': [],
            'series_2_spatial': [],
            'series_3_temporal': [],
            'series_4_narratives': [],
            'anchors_needed': [],
            'uncategorized': []
        }
        
        spatial_keywords = ['interior', 'space', 'room', 'environment', 'architecture']
        temporal_keywords = ['time', 'movement', 'motion', 'temporal', 'gesture']
        
        for piece in self.portfolio:
            tags_desc = (str(piece.get('tags', [])) + ' ' + 
                        piece.get('description', '')).lower()
            
            categorized = False
            
            # Series 1: Foundation
            if (piece.get('price', 0) < 15000 and 
                len(piece.get('description', '')) < 500):
                collections['series_1_foundation'].append(piece)
                categorized = True
            
            # Series 4: Narratives
            elif (piece.get('price', 0) > 35000 or 
                  len(piece.get('description', '')) > 800):
                collections['series_4_narratives'].append(piece)
                categorized = True
            
            # Series 2: Spatial
            elif any(kw in tags_desc for kw in spatial_keywords):
                collections['series_2_spatial'].append(piece)
                categorized = True
            
            # Series 3: Temporal
            elif any(kw in tags_desc for kw in temporal_keywords):
                collections['series_3_temporal'].append(piece)
                categorized = True
            
            if not categorized:
                collections['uncategorized'].append(piece)
        
        # Export to JSON
        with open('categorized_collections.json', 'w', encoding='utf-8') as f:
            json.dump(collections, f, indent=2, ensure_ascii=False)
        
        print("\n✅ Collections exported to: categorized_collections.json")
        
        for series, pieces in collections.items():
            print(f"  • {series}: {len(pieces)} pieces")
        
        return collections
    
    def generate_anchor_specifications(self):
        """Generate detailed technical specifications for anchor pieces"""
        print("\n" + "="*70)
        print("🎨 ANCHOR PIECE TECHNICAL SPECIFICATIONS")
        print("="*70)
        
        # Analyze Foundation characteristics
        foundation = [p for p in self.portfolio if p.get('price', 0) < 15000]
        narratives = [p for p in self.portfolio if p.get('price', 0) > 35000]
        
        if foundation:
            avg_foundation_price = sum(p.get('price', 0) for p in foundation) / len(foundation)
        else:
            avg_foundation_price = 10000
        
        if narratives:
            avg_narrative_price = sum(p.get('price', 0) for p in narratives) / len(narratives)
        else:
            avg_narrative_price = 45000
        
        specs = {
            'anchor_1_geometric_escalation': {
                'purpose': 'Bridge flat minimalism to multi-plane complexity',
                'visual_strategy': 'Foundation composition with increased fragmentation',
                'geometric_planes': '3-4 (vs Foundation 1-2)',
                'color_palette': '2-3 colors maximum',
                'subject': 'Single figure beginning to fragment',
                'size_cm': [80, 100],
                'price_sek': int((avg_foundation_price + avg_narrative_price) * 0.45),
                'target_market': 'Collectors graduating from Foundation series'
            },
            'anchor_2_chromatic_bridge': {
                'purpose': 'Transition limited palette to full color complexity',
                'visual_strategy': 'Minimalist composition with expanded palette',
                'geometric_planes': '5-7 planes',
                'color_palette': '5-6 distinct color zones',
                'subject': 'Familiar Foundation form in expanded palette',
                'size_cm': [90, 110],
                'price_sek': int((avg_foundation_price + avg_narrative_price) * 0.55),
                'target_market': 'Design-focused collectors, color theory enthusiasts'
            },
            'anchor_3_narrative_primer': {
                'purpose': 'Introduce narrative elements without overwhelming complexity',
                'visual_strategy': 'Accessible composition with symbolic layering',
                'geometric_planes': '6-8 planes',
                'color_palette': 'Full palette with intentional color relationships',
                'subject': 'Cultural reference or recognizable symbol',
                'size_cm': [100, 120],
                'price_sek': int((avg_foundation_price + avg_narrative_price) * 0.70),
                'target_market': 'Bridge to institutional collectors'
            }
        }
        
        for anchor_name, spec in specs.items():
            print(f"\n{anchor_name.replace('_', ' ').upper()}")
            print("-" * 70)
            for key, value in spec.items():
                print(f"  {key.replace('_', ' ').title()}: {value}")
        
        # Export specs
        with open('anchor_specifications.json', 'w', encoding='utf-8') as f:
            json.dump(specs, f, indent=2, ensure_ascii=False)
        
        print("\n✅ Specifications exported to: anchor_specifications.json")
        
        return specs


def main():
    """Run comprehensive advanced analysis"""
    print("="*70)
    print("ADVANCED CURATORIAL ANALYSIS")
    print("Linnea Moritz Portfolio Strategy Refinement")
    print("="*70)
    
    analyzer = AdvancedCurationalAnalysis()
    
    # Run all analyses
    analyzer.color_palette_analysis()
    analyzer.geometric_complexity_matrix()
    analyzer.subject_matter_breakdown()
    analyzer.identify_series_archetypes()
    analyzer.export_categorized_collections()
    analyzer.generate_anchor_specifications()
    
    print("\n" + "="*70)
    print("✅ ADVANCED ANALYSIS COMPLETE")
    print("="*70)
    print("\nGenerated files:")
    print("  • categorized_collections.json - Pieces organized by series")
    print("  • anchor_specifications.json - Technical specs for new works")
    print("\nNext steps:")
    print("  1. Review categorized_collections.json")
    print("  2. Manually adjust categorization if needed")
    print("  3. Use anchor_specifications.json as painting guide")
    print("  4. Create Shopify collections matching the series structure")


if __name__ == "__main__":
    main()
