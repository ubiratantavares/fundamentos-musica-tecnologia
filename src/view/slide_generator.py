from pptx import Presentation
from pptx.util import Inches, Pt
from src.model.musical_elements import LessonContent

class SlideGenerator:
    def generate_presentation(self, content: LessonContent, filepath: str):
        prs = Presentation()
        
        # Title Slide
        slide_layout = prs.slide_layouts[0] # Title Slide
        slide = prs.slides.add_slide(slide_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        title.text = content.title
        subtitle.text = content.footer

        # Content Slide
        slide_layout = prs.slide_layouts[1] # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        title = slide.shapes.title
        title.text = "Conteúdo da Aula"
        
        body = slide.placeholders[1]
        tf = body.text_frame
        
        for topic in content.topics:
            p = tf.add_paragraph()
            p.text = topic
            p.level = 0
            
        prs.save(filepath)
