# build_quiz.py - Script para criar executável do Quiz Bíblico

import PyInstaller.__main__
import os
import shutil

def criar_executavel():
    # Configurações do PyInstaller
    parametros = [
        'quiz_biblico.py',           # Arquivo principal
        '--name=QuizBiblico',        # Nome do executável
        '--onefile',                 # Criar um único arquivo executável
        '--windowed',                # Sem console (aplicação GUI)
        '--icon=quiz.ico',           # Ícone do programa
        '--add-data=perguntas_biblicas.py;.',  # Incluir arquivo de perguntas
        '--clean',                   # Limpar cache
        '--noconfirm',               # Não pedir confirmação
    ]
    
    print("Iniciando construção do executável...")
    print(f"Parâmetros: {' '.join(parametros)}")
    
    try:
        # Executar PyInstaller
        PyInstaller.__main__.run(parametros)
        
        print("\n✅ Executável criado com sucesso!")
        print("📁 O executável estará na pasta 'dist'")
        print("📝 Nome: QuizBiblico.exe")
        
    except Exception as e:
        print(f"\n❌ Erro ao criar executável: {e}")

if __name__ == "__main__":
    criar_executavel()