from src.model.musical_elements import Note, Scale, Chord, LessonContent
from src.view.musicxml_generator import MusicXMLGenerator
from src.view.slide_generator import SlideGenerator
import os

class LessonController:
    def __init__(self):
        self.musicxml_generator = MusicXMLGenerator()
        self.slide_generator = SlideGenerator()

    def create_lesson_materials(self, output_dir: str):
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # 1. Create Scale Data (C Major)
        c_major_notes = [
            Note('C4'), Note('D4'), Note('E4'), Note('F4'), 
            Note('G4'), Note('A4'), Note('B4'), Note('C5')
        ]
        c_major_scale = Scale(Note('C'), 'Major', c_major_notes)
        
        # 2. Create Triads Data (C Major)
        # I, ii, iii, IV, V, vi, vii°
        triads = [
            Chord(Note('C'), 'Maj', [Note('C4'), Note('E4'), Note('G4')]),
            Chord(Note('D'), 'min', [Note('D4'), Note('F4'), Note('A4')]),
            Chord(Note('E'), 'min', [Note('E4'), Note('G4'), Note('B4')]),
            Chord(Note('F'), 'Maj', [Note('F4'), Note('A4'), Note('C5')]),
            Chord(Note('G'), 'Maj', [Note('G4'), Note('B4'), Note('D5')]),
            Chord(Note('A'), 'min', [Note('A4'), Note('C5'), Note('E5')]),
            Chord(Note('B'), 'dim', [Note('B4'), Note('D5'), Note('F5')])
        ]

        # 3. Generate MusicXML
        self.musicxml_generator.generate_scale_score(
            c_major_scale, 
            os.path.join(output_dir, 'escala_do_maior.musicxml')
        )
        self.musicxml_generator.generate_chord_score(
            triads, 
            os.path.join(output_dir, 'triades_do_maior.musicxml')
        )

        # 4. Generate Slides
        content = LessonContent(
            title="Fundamentos da Harmonia Tonal Aplicados ao Teclado",
            topics=[
                "1. Conceito de Escala Maior (Dó Maior)",
                "2. Formação das Tríades do Campo Harmônico",
                "3. Funções Harmônicas Básicas",
                "4. Aplicação Prática no Teclado"
            ],
            footer="Uma abordagem didático-tecnológica"
        )
        self.slide_generator.generate_presentation(
            content, 
            os.path.join(output_dir, 'apresentacao_aula.pptx')
        )
