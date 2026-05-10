# criar_executavel.py - Script avançado para criar executável

import os
import sys
import subprocess
import shutil
from pathlib import Path

def verificar_arquivos():
    """Verifica se todos os arquivos necessários existem"""
    arquivos_necessarios = [
        'quiz_biblico.py',
        'perguntas_biblicas.py',
        'quiz.ico'
    ]
    
    print("🔍 Verificando arquivos necessários...")
    
    for arquivo in arquivos_necessarios:
        if not os.path.exists(arquivo):
            print(f"❌ Arquivo não encontrado: {arquivo}")
            return False
        print(f"✅ {arquivo} encontrado")
    
    return True

def limpar_pastas_anteriores():
    """Limpa pastas de builds anteriores"""
    pastas_para_limpar = ['build', 'dist', '__pycache__']
    
    print("\n🧹 Limpando pastas de builds anteriores...")
    
    for pasta in pastas_para_limpar:
        if os.path.exists(pasta):
            try:
                shutil.rmtree(pasta)
                print(f"✅ Pasta '{pasta}' removida")
            except Exception as e:
                print(f"⚠️  Não foi possível remover '{pasta}': {e}")

def criar_executavel_pyinstaller():
    """Executa o PyInstaller para criar o executável"""
    print("\n🚀 Iniciando construção do executável...")
    
    # Comando PyInstaller
    comando = [
        'pyinstaller',
        'quiz_biblico.py',           # Arquivo principal
        '--name=QuizBiblico',        # Nome do executável
        '--onefile',                 # Um único arquivo .exe
        '--windowed',                # Aplicação GUI (sem console)
        '--icon=quiz.ico',           # Ícone personalizado
        '--add-data', 'perguntas_biblicas.py;.',  # Incluir dados
        '--clean',                   # Limpar cache
        '--noconfirm',               # Não pedir confirmação
        '--hidden-import=PySide6',   # Garantir import do PySide6
        '--hidden-import=PySide6.QtWidgets',
        '--hidden-import=PySide6.QtCore',
        '--hidden-import=PySide6.QtGui',
    ]
    
    print(f"📋 Comando: {' '.join(comando)}")
    
    try:
        # Executar o comando
        resultado = subprocess.run(comando, capture_output=True, text=True)
        
        if resultado.returncode == 0:
            print("\n✅ Build concluído com sucesso!")
            print(f"📁 Executável criado em: dist/QuizBiblico.exe")
            
            # Verificar tamanho do executável
            caminho_exe = os.path.join('dist', 'QuizBiblico.exe')
            if os.path.exists(caminho_exe):
                tamanho = os.path.getsize(caminho_exe) / (1024 * 1024)  # MB
                print(f"📏 Tamanho do executável: {tamanho:.2f} MB")
        else:
            print(f"\n❌ Erro durante o build:")
            print(f"Stdout: {resultado.stdout}")
            print(f"Stderr: {resultado.stderr}")
            
    except FileNotFoundError:
        print("\n❌ PyInstaller não encontrado. Instale com: pip install pyinstaller")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")

def criar_arquivo_bat():
    """Cria um arquivo .bat para facilitar a execução"""
    print("\n📝 Criando arquivo de lote para execução...")
    
    conteudo_bat = """@echo off
echo ========================================
echo        QUIZ BÍBLICO - EXECUTÁVEL
echo ========================================
echo.
echo Executando o Quiz Bíblico...
echo.
dist\\QuizBiblico.exe
pause
"""
    
    with open('executar_quiz.bat', 'w', encoding='utf-8') as f:
        f.write(conteudo_bat)
    
    print("✅ Arquivo 'executar_quiz.bat' criado")

def main():
    """Função principal"""
    print("=" * 50)
    print("   CONSTRUTOR DE EXECUTÁVEL - QUIZ BÍBLICO")
    print("=" * 50)
    print()
    
    # Verificar arquivos
    if not verificar_arquivos():
        print("\n❌ Arquivos necessários não encontrados.")
        print("   Certifique-se de ter na mesma pasta:")
        print("   - quiz_biblico.py")
        print("   - perguntas_biblicas.py")
        print("   - quiz.ico")
        input("\nPressione Enter para sair...")
        return
    
    # Limpar builds anteriores
    limpar_pastas_anteriores()
    
    # Criar executável
    criar_executavel_pyinstaller()
    
    # Criar arquivo .bat
    criar_arquivo_bat()
    
    print("\n" + "=" * 50)
    print("   PROCESSO CONCLUÍDO!")
    print("=" * 50)
    print("\n📂 Conteúdo criado:")
    print("   - dist/QuizBiblico.exe (executável principal)")
    print("   - executar_quiz.bat (para facilitar a execução)")
    print("\n🎯 Para distribuir, envie apenas o arquivo:")
    print("   QuizBiblico.exe (da pasta 'dist')")
    print("\n⚠️  Nota: O executável pode ser grande (50-100MB)")
    print("   devido às bibliotecas PySide6 incluídas.")
    
    input("\nPressione Enter para sair...")

if __name__ == "__main__":
    main()