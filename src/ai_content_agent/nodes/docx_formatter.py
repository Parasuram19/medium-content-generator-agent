import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from bs4 import BeautifulSoup, Tag
import markdown

def docx_formatter_node(state: dict):
    md_content = state["final_output"]
    image_prompt = state.get("image_prompt", "")
    
    # 1. Setup output directory and filename
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    
    # Create a clean filename from the selected branch
    branch_name = state.get("selected_branch", "article").replace(" ", "_").replace(":", "").replace("/", "-")[:30]
    output_path = os.path.join(output_dir, f"{branch_name}.docx")
    
    # 2. Initialize Document and set default Medium-like styles
    doc = Document()
    style = doc.styles['Normal']
    style.font.name = 'Georgia' # Medium uses a serif font for body text
    style.font.size = Pt(12)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(12)
    
    # 3. Convert Markdown to HTML, then parse with BeautifulSoup
    html = markdown.markdown(md_content)
    soup = BeautifulSoup(html, 'html.parser')
    
    # 4. Iterate through elements and apply styling
    for element in soup.find_all(['h1', 'h2', 'h3', 'p', 'blockquote', 'ul', 'ol', 'img', 'hr']):
        
        if element.name == 'h1':
            p = doc.add_heading(element.get_text(), level=1)
            for run in p.runs:
                run.font.name = 'Arial'
                run.font.size = Pt(24)
                run.font.color.rgb = RGBColor(0, 0, 0)
                
        elif element.name == 'h2':
            p = doc.add_heading(element.get_text(), level=2)
            for run in p.runs:
                run.font.name = 'Arial'
                run.font.size = Pt(18)
                
        elif element.name == 'h3':
            p = doc.add_heading(element.get_text(), level=3)
            for run in p.runs:
                run.font.name = 'Arial'
                run.font.size = Pt(14)
                
        elif element.name == 'p':
            p = doc.add_paragraph()
            # Handle inline formatting (bold, italic, code)
            for child in element.children:
                if isinstance(child, Tag):
                    if child.name in ['strong', 'b']:
                        run = p.add_run(child.get_text())
                        run.bold = True
                    elif child.name in ['em', 'i']:
                        run = p.add_run(child.get_text())
                        run.italic = True
                    elif child.name == 'code':
                        run = p.add_run(child.get_text())
                        run.font.name = 'Courier New'
                        run.font.size = Pt(11)
                    else:
                        p.add_run(child.get_text())
                else:
                    p.add_run(str(child))
            
            # Apply paragraph formatting
            for run in p.runs:
                if run.font.name != 'Courier New':
                    run.font.name = 'Georgia'
                    run.font.size = Pt(12)
                    
        elif element.name == 'blockquote':
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(24)
            run = p.add_run(element.get_text())
            run.font.name = 'Georgia'
            run.font.size = Pt(12)
            run.italic = True
            run.font.color.rgb = RGBColor(100, 100, 100) # Medium grey for quotes
            
        elif element.name in ['ul', 'ol']:
            for li in element.find_all('li', recursive=False):
                style_name = 'List Bullet' if element.name == 'ul' else 'List Number'
                p = doc.add_paragraph(li.get_text(), style=style_name)
                p.paragraph_format.line_spacing = 1.5
                for run in p.runs:
                    run.font.name = 'Georgia'
                    run.font.size = Pt(12)
                    
        elif element.name == 'img':
            # Since we don't have the actual image file, add a styled placeholder
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run("[Header Image Placeholder: Generate using the prompt on the next page]")
            run.bold = True
            run.font.color.rgb = RGBColor(150, 150, 150)
            
        elif element.name == 'hr':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(12)
            run = p.add_run("-" * 60)
            run.font.color.rgb = RGBColor(220, 220, 220)

    # 5. Add the Image Prompt at the very end on a new page
    if image_prompt:
        doc.add_page_break()
        p = doc.add_heading("Image Generation Prompt", level=1)
        p = doc.add_paragraph(image_prompt)
        p.paragraph_format.line_spacing = 1.5
        for run in p.runs:
            run.font.name = 'Arial'
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(80, 80, 80)
            
    # 6. Save the document
    doc.save(output_path)
    print(f"\n✅ Successfully generated DOCX: {output_path}")
    
    return {"docx_path": output_path}