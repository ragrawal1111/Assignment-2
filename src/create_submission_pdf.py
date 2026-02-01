"""
Automated PDF Generation and Graph Embedding
Converts FINAL_ANALYSIS_REPORT.md to PDF and embeds performance graphs
"""

import os
import subprocess
import sys
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed."""
    required = {
        'pypandoc': 'pypandoc',
        'PyPDF2': 'PyPDF2',
        'reportlab': 'reportlab',
        'python-docx': 'python-docx'
    }
    
    missing = []
    for package, import_name in required.items():
        try:
            __import__(import_name.replace('-', '_'))
        except ImportError:
            missing.append(package)
    
    if missing:
        print("Missing packages. Installing...")
        for package in missing:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    
    return True

def convert_markdown_to_pdf():
    """Convert FINAL_ANALYSIS_REPORT.md to PDF using pandoc."""
    print("Converting markdown to PDF...")
    
    input_file = "analysis/FINAL_ANALYSIS_REPORT.md"
    output_file = "Rajiv_Agrawal_MSCS532_Assignment2.pdf"
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found!")
        return False
    
    try:
        # Use pandoc to convert markdown to PDF
        cmd = [
            'pandoc',
            input_file,
            '-o', output_file,
            '--pdf-engine=wkhtmltopdf',
            '-V', 'geometry:margin=1in',
            '-V', 'fontsize=12pt',
            '-V', 'linestretch=2'  # Double spacing
        ]
        
        subprocess.run(cmd, check=True)
        print(f"✅ Generated: {output_file}")
        return True
    
    except Exception as e:
        print(f"Error converting to PDF: {e}")
        print("\nTrying alternative method with pypandoc...")
        
        try:
            import pypandoc
            pypandoc.convert_file(
                input_file,
                'pdf',
                outputfile=output_file,
                extra_args=['--pdf-engine=wkhtmltopdf']
            )
            print(f"✅ Generated: {output_file}")
            return True
        except Exception as e2:
            print(f"Error: {e2}")
            return False

def embed_graphs_in_pdf():
    """Embed performance graphs into the PDF."""
    print("\nEmbedding graphs into PDF...")
    
    try:
        from PyPDF2 import PdfMerger, PdfReader
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter, A4
        from PIL import Image
        import io
        
        pdf_file = "Rajiv_Agrawal_MSCS532_Assignment2.pdf"
        graphs = [
            "results/performance_by_dataset_type.png",
            "results/algorithm_comparison.png",
            "results/scalability_analysis.png",
            "results/performance_ratio.png"
        ]
        
        # Create individual PDF pages for each graph
        graph_pdfs = []
        
        for idx, graph_file in enumerate(graphs):
            if not os.path.exists(graph_file):
                print(f"Warning: {graph_file} not found, skipping...")
                continue
            
            print(f"  Processing {os.path.basename(graph_file)}...")
            
            # Create a PDF with the image
            temp_pdf = f"temp_graph_{idx}.pdf"
            c = canvas.Canvas(temp_pdf, pagesize=letter)
            
            # Open image to get dimensions
            img = Image.open(graph_file)
            img_width, img_height = img.size
            
            # Calculate scaling to fit on letter page (8.5" x 11")
            page_width, page_height = letter
            margin = 0.5 * 72  # 0.5 inch margins in points
            
            max_width = page_width - (2 * margin)
            max_height = page_height - (2 * margin)
            
            # Scale image to fit
            scale = min(max_width / img_width, max_height / img_height)
            new_width = img_width * scale
            new_height = img_height * scale
            
            # Center on page
            x = (page_width - new_width) / 2
            y = page_height - margin - new_height
            
            # Draw image
            c.drawImage(graph_file, x, y, width=new_width, height=new_height)
            
            # Add caption
            caption = f"Figure {idx + 1}: {os.path.basename(graph_file).replace('.png', '').replace('_', ' ').title()}"
            c.setFont("Helvetica-Oblique", 10)
            c.drawString(margin, y - 20, caption)
            
            c.save()
            graph_pdfs.append(temp_pdf)
        
        if not graph_pdfs:
            print("No graphs found to embed.")
            return True
        
        # Merge original PDF with graph PDFs
        print(f"\nMerging {len(graph_pdfs)} graphs into PDF...")
        merger = PdfMerger()
        
        # Add main document
        merger.append(pdf_file)
        
        # Add graphs before the appendix (or at the end)
        for graph_pdf in graph_pdfs:
            merger.append(graph_pdf)
        
        # Create merged output
        output_file = "Rajiv_Agrawal_MSCS532_Assignment2_with_graphs.pdf"
        merger.write(output_file)
        merger.close()
        
        # Clean up temporary PDFs
        for temp_pdf in graph_pdfs:
            os.remove(temp_pdf)
        
        print(f"✅ Generated: {output_file}")
        print(f"   (Graphs embedded: {len(graph_pdfs)})")
        
        return True
    
    except Exception as e:
        print(f"Error embedding graphs: {e}")
        print("Note: Graphs can be added manually to the PDF using a PDF editor")
        return False

def generate_html_version():
    """Generate an HTML version as alternative."""
    print("\nGenerating HTML version...")
    
    try:
        import markdown
        
        input_file = "analysis/FINAL_ANALYSIS_REPORT.md"
        output_file = "Rajiv_Agrawal_MSCS532_Assignment2.html"
        
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        html_content = markdown.markdown(content, extensions=['extra', 'codehilite'])
        
        # Wrap in HTML document
        full_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Assignment 2: Divide-and-Conquer Algorithms</title>
            <style>
                body {{
                    font-family: 'Times New Roman', serif;
                    line-height: 2;
                    max-width: 900px;
                    margin: 0 auto;
                    padding: 40px;
                    font-size: 12pt;
                }}
                h1, h2, h3 {{
                    margin-top: 1.5em;
                }}
                table {{
                    border-collapse: collapse;
                    width: 100%;
                    margin: 1em 0;
                }}
                th, td {{
                    border: 1px solid #000;
                    padding: 8px;
                    text-align: left;
                }}
                th {{
                    background-color: #f0f0f0;
                }}
                img {{
                    max-width: 100%;
                    margin: 1em 0;
                    border: 1px solid #ddd;
                }}
                .caption {{
                    font-style: italic;
                    text-align: center;
                    margin-bottom: 1em;
                }}
                code {{
                    background-color: #f5f5f5;
                    padding: 2px 4px;
                    font-family: monospace;
                }}
            </style>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(full_html)
        
        print(f"✅ Generated: {output_file}")
        return True
    
    except Exception as e:
        print(f"Note: Could not generate HTML version: {e}")
        return False

def main():
    """Main function."""
    print("=" * 60)
    print("AUTOMATED PDF GENERATION & GRAPH EMBEDDING")
    print("=" * 60)
    print(f"\nStudent: Rajiv Agrawal")
    print(f"Course: MSCS-532-M80")
    print(f"Assignment: 2\n")
    
    # Check if we're in the right directory
    if not os.path.exists("analysis/FINAL_ANALYSIS_REPORT.md"):
        print("Error: FINAL_ANALYSIS_REPORT.md not found!")
        print("Please run this script from the Assignment2 directory.")
        return False
    
    # Check dependencies
    print("Checking dependencies...")
    try:
        check_dependencies()
        print("✅ All dependencies ready\n")
    except Exception as e:
        print(f"Warning: Could not install dependencies: {e}")
        print("Some features may not work.\n")
    
    # Convert markdown to PDF
    success = convert_markdown_to_pdf()
    
    if success:
        # Embed graphs
        embed_graphs_in_pdf()
        
        # Generate HTML version
        generate_html_version()
        
        print("\n" + "=" * 60)
        print("✅ CONVERSION COMPLETE!")
        print("=" * 60)
        print("\nFiles Generated:")
        print("1. Rajiv_Agrawal_MSCS532_Assignment2.pdf")
        print("2. Rajiv_Agrawal_MSCS532_Assignment2_with_graphs.pdf (if embedding succeeded)")
        print("3. Rajiv_Agrawal_MSCS532_Assignment2.html (alternative format)")
        print("\nNext Steps:")
        print("1. Review the PDF to ensure formatting is correct")
        print("2. If graphs didn't embed, add them manually using a PDF editor")
        print("3. Setup GitHub repository")
        print("4. Submit to course portal")
        print("\n" + "=" * 60)
        
        return True
    else:
        print("\n❌ PDF conversion failed")
        print("\nAlternative: You can manually:")
        print("1. Copy the markdown content to Microsoft Word")
        print("2. Format it (double-spaced, Times New Roman, 12pt)")
        print("3. Insert the 4 PNG graphs")
        print("4. Export as PDF")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
