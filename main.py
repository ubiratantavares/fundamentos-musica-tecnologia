from src.controller.lesson_controller import LessonController
import os

def main():
    print("Iniciando geração de materiais da aula...")
    controller = LessonController()
    
    # Output directory
    output_dir = os.path.join(os.getcwd(), 'output')
    
    try:
        controller.create_lesson_materials(output_dir)
        print(f"Materiais gerados com sucesso em: {output_dir}")
        print("- escala_do_maior.musicxml")
        print("- triades_do_maior.musicxml")
        print("- apresentacao_aula.pptx")
    except Exception as e:
        print(f"Erro ao gerar materiais: {e}")
        print("Verifique se as dependências estão instaladas: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
