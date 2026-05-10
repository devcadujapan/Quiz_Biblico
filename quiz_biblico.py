import sys
import random
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QPushButton, QRadioButton, 
                               QButtonGroup, QStackedWidget, QMessageBox, QFrame)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor, QPalette

# Importar perguntas do arquivo separado
try:
    from perguntas_biblicas import obter_perguntas
    PERGUNTAS_BIBLICAS = obter_perguntas()
except ImportError:
    # Fallback caso o arquivo não exista
    PERGUNTAS_BIBLICAS = [
        {
            "pergunta": "Quantos livros tem a Bíblia Sagrada?",
            "alternativas": ["66 livros", "73 livros", "27 livros"],
            "resposta_correta": 0,
            "explicacao": "A Bíblia Protestante tem 66 livros (39 no Antigo Testamento e 27 no Novo Testamento).",
            "versiculo": "Toda a Escritura é inspirada por Deus. - 2 Timóteo 3:16"
        }
    ]

class TelaInicial(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 50, 50, 50)
        layout.setSpacing(30)
        
        # Ícone decorativo
        icone_label = QLabel("✝")
        icone_label.setFont(QFont("Arial", 48))
        icone_label.setAlignment(Qt.AlignCenter)
        icone_label.setStyleSheet("color: #3498db;")
        
        # Título do quiz
        titulo = QLabel("QUIZ BÍBLICO")
        titulo.setFont(QFont("Arial", 36, QFont.Bold))
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("color: #ecf0f1;")
        
        # Subtítulo
        subtitulo = QLabel("Teste seu conhecimento sobre a Bíblia Sagrada")
        subtitulo.setFont(QFont("Arial", 18))
        subtitulo.setAlignment(Qt.AlignCenter)
        subtitulo.setStyleSheet("color: #bdc3c7;")
        
        # Card de instruções
        card_instrucoes = QFrame()
        card_instrucoes.setStyleSheet("""
            QFrame {
                background-color: #34495e;
                border-radius: 15px;
                border: 1px solid #2c3e50;
            }
        """)
        
        instrucoes_layout = QVBoxLayout(card_instrucoes)
        instrucoes_layout.setContentsMargins(30, 30, 30, 30)
        instrucoes_layout.setSpacing(15)
        
        instrucoes_titulo = QLabel("Como Jogar")
        instrucoes_titulo.setFont(QFont("Arial", 16, QFont.Bold))
        instrucoes_titulo.setStyleSheet("color: #3498db;")
        instrucoes_titulo.setAlignment(Qt.AlignCenter)
        
        instrucoes_texto = QLabel(
            "• Você responderá 10 perguntas sobre a Bíblia\n"
            "• Cada pergunta tem 3 alternativas\n"
            "• Tente acertar o máximo possível!\n"
            "• Após cada resposta, verá uma explicação bíblica"
        )
        instrucoes_texto.setFont(QFont("Arial", 14))
        instrucoes_texto.setStyleSheet("color: #ecf0f1;")
        instrucoes_texto.setAlignment(Qt.AlignLeft)
        
        instrucoes_layout.addWidget(instrucoes_titulo)
        instrucoes_layout.addWidget(instrucoes_texto)
        
        # Botão para iniciar
        self.btn_iniciar = QPushButton("INICIAR QUIZ")
        self.btn_iniciar.setFont(QFont("Arial", 18, QFont.Bold))
        self.btn_iniciar.setMinimumHeight(60)
        self.btn_iniciar.setCursor(Qt.PointingHandCursor)
        
        # Estilo do botão
        self.btn_iniciar.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 10px;
                border: none;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #1c5a7d;
            }
        """)
        
        # Versículo inspirador
        versiculo_label = QLabel("'Examinais as Escrituras, porque vós cuidais ter nelas a vida eterna, e são elas que de mim testificam.' - João 5:39")
        versiculo_label.setFont(QFont("Arial", 11))
        versiculo_label.setAlignment(Qt.AlignCenter)
        versiculo_label.setWordWrap(True)
        versiculo_label.setStyleSheet("color: #7f8c8d; margin-top: 20px; font-style: italic;")
        
        layout.addStretch()
        layout.addWidget(icone_label)
        layout.addWidget(titulo)
        layout.addWidget(subtitulo)
        layout.addSpacing(20)
        layout.addWidget(card_instrucoes)
        layout.addWidget(self.btn_iniciar)
        layout.addWidget(versiculo_label)
        layout.addStretch()
        
        self.setLayout(layout)

class TelaPergunta(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.texto_labels = []  # Para armazenar os labels de texto
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        # Cabeçalho com contador e pontuação
        cabecalho = QWidget()
        cabecalho_layout = QHBoxLayout(cabecalho)
        cabecalho_layout.setContentsMargins(0, 0, 0, 0)
        
        self.contador_label = QLabel("Pergunta 1 de 10")
        self.contador_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.contador_label.setStyleSheet("color: #3498db;")
        
        self.pontuacao_label = QLabel("Pontuação: 0")
        self.pontuacao_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.pontuacao_label.setStyleSheet("color: #2ecc71;")
        self.pontuacao_label.setAlignment(Qt.AlignRight)
        
        cabecalho_layout.addWidget(self.contador_label)
        cabecalho_layout.addStretch()
        cabecalho_layout.addWidget(self.pontuacao_label)
        
        # Card da pergunta
        card_pergunta = QFrame()
        card_pergunta.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
                border-radius: 15px;
                border: 1px solid #34495e;
            }
        """)
        
        pergunta_layout = QVBoxLayout(card_pergunta)
        pergunta_layout.setContentsMargins(30, 30, 30, 30)
        pergunta_layout.setSpacing(20)
        
        # Pergunta
        self.pergunta_label = QLabel()
        self.pergunta_label.setFont(QFont("Arial", 22, QFont.Bold))
        self.pergunta_label.setWordWrap(True)
        self.pergunta_label.setAlignment(Qt.AlignCenter)
        self.pergunta_label.setStyleSheet("color: #ecf0f1; line-height: 1.4; padding: 10px;")
        
        pergunta_layout.addWidget(self.pergunta_label)
        
        # Separador
        separador = QFrame()
        separador.setFrameShape(QFrame.HLine)
        separador.setStyleSheet("background-color: #34495e;")
        separador.setFixedHeight(2)
        
        pergunta_layout.addWidget(separador)
        
        # Grupo para os botões de rádio
        self.alternativas_group = QButtonGroup()
        self.alternativas_group.setExclusive(True)
        
        # Layout para alternativas
        alternativas_layout = QVBoxLayout()
        alternativas_layout.setSpacing(12)
        alternativas_layout.setContentsMargins(10, 10, 10, 10)
        
        # Limpar lista de labels
        self.texto_labels = []
        
        # Criar 3 botões de rádio para as alternativas
        self.radio_buttons = []
        for i in range(3):
            # Container para cada alternativa
            alternativa_container = QFrame()
            alternativa_container.setMinimumHeight(70)
            alternativa_container.setMaximumHeight(100)
            alternativa_container.setStyleSheet("""
                QFrame {
                    background-color: #2c3e50;
                    border-radius: 10px;
                    border: 2px solid #34495e;
                }
                QFrame:hover {
                    background-color: #3a506b;
                    border: 2px solid #3498db;
                }
            """)
            
            container_layout = QHBoxLayout(alternativa_container)
            container_layout.setContentsMargins(15, 10, 15, 10)
            container_layout.setSpacing(15)
            
            # Botão de rádio
            radio = QRadioButton()
            radio.setFont(QFont("Arial", 1))
            radio.setFixedSize(24, 24)
            radio.setStyleSheet("""
                QRadioButton {
                    background-color: transparent;
                }
                QRadioButton::indicator {
                    width: 22px;
                    height: 22px;
                    border-radius: 11px;
                    border: 2px solid #7f8c8d;
                    background-color: #1a252f;
                }
                QRadioButton::indicator:checked {
                    background-color: #3498db;
                    border: 2px solid #3498db;
                }
                QRadioButton::indicator:hover {
                    border: 2px solid #3498db;
                }
            """)
        
            # Label para o texto da alternativa
            texto_label = QLabel()
            texto_label.setFont(QFont("Arial", 16))
            texto_label.setMinimumHeight(60)
            texto_label.setMinimumWidth(200)
            texto_label.setStyleSheet("""
                color: #ecf0f1;
                background-color: #34495e;
                padding: 10px 15px;
                border-radius: 8px;
                border: 1px solid #2c3e50;
            """)
            texto_label.setWordWrap(True)
            texto_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        
            # Adicionar widgets ao container
            container_layout.addWidget(radio)
            container_layout.addWidget(texto_label, 1)
        
            # Armazenar referências
            self.radio_buttons.append(radio)
            self.texto_labels.append(texto_label)
            self.alternativas_group.addButton(radio, i)
        
            # Adicionar ao layout
            alternativas_layout.addWidget(alternativa_container)
        
        pergunta_layout.addLayout(alternativas_layout)
        
        # Botão para confirmar resposta
        self.btn_confirmar = QPushButton("CONFIRMAR RESPOSTA")
        self.btn_confirmar.setFont(QFont("Arial", 16, QFont.Bold))
        self.btn_confirmar.setMinimumHeight(55)
        self.btn_confirmar.setCursor(Qt.PointingHandCursor)
        self.btn_confirmar.setEnabled(False)
        
        # Estilo do botão
        self.btn_confirmar.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border-radius: 10px;
                border: none;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #219653;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
            QPushButton:disabled {
                background-color: #2c3e50;
                color: #7f8c8d;
            }
        """)
        
        layout.addWidget(cabecalho)
        layout.addWidget(card_pergunta)
        layout.addWidget(self.btn_confirmar)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def limpar_selecao(self):
        """Desmarca todos os botões de rádio"""
        self.alternativas_group.setExclusive(False)
        for radio in self.radio_buttons:
            radio.setChecked(False)
        self.alternativas_group.setExclusive(True)
    
    def atualizar_alternativas(self, alternativas):
        """Atualiza o texto das alternativas"""
        for i, label in enumerate(self.texto_labels):
            if i < len(alternativas):
                label.setText(alternativas[i])
                label.setVisible(True)
            else:
                label.setText("")
                label.setVisible(False)
        
        # Garantir que nenhum botão esteja selecionado
        self.limpar_selecao()

class TelaResultado(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 50, 50, 50)
        layout.setSpacing(30)
        
        # Título do resultado
        self.titulo_resultado = QLabel("RESULTADO FINAL")
        self.titulo_resultado.setFont(QFont("Arial", 36, QFont.Bold))
        self.titulo_resultado.setAlignment(Qt.AlignCenter)
        self.titulo_resultado.setStyleSheet("color: #ecf0f1;")
        
        # Card da pontuação
        card_pontuacao = QFrame()
        card_pontuacao.setStyleSheet("""
            QFrame {
                background-color: #2c3e50;
                border-radius: 20px;
                border: 2px solid #34495e;
            }
        """)
        
        pontuacao_layout = QVBoxLayout(card_pontuacao)
        pontuacao_layout.setContentsMargins(40, 40, 40, 40)
        pontuacao_layout.setSpacing(20)
        
        self.pontuacao_label = QLabel()
        self.pontuacao_label.setFont(QFont("Arial", 72, QFont.Bold))
        self.pontuacao_label.setAlignment(Qt.AlignCenter)
        
        self.porcentagem_label = QLabel()
        self.porcentagem_label.setFont(QFont("Arial", 24))
        self.porcentagem_label.setAlignment(Qt.AlignCenter)
        
        pontuacao_layout.addWidget(self.pontuacao_label)
        pontuacao_layout.addWidget(self.porcentagem_label)
        
        # Card da mensagem
        card_mensagem = QFrame()
        card_mensagem.setStyleSheet("""
            QFrame {
                background-color: #34495e;
                border-radius: 15px;
                border: 1px solid #2c3e50;
            }
        """)
        
        mensagem_layout = QVBoxLayout(card_mensagem)
        mensagem_layout.setContentsMargins(30, 30, 30, 30)
        mensagem_layout.setSpacing(15)
        
        self.mensagem_titulo = QLabel()
        self.mensagem_titulo.setFont(QFont("Arial", 20, QFont.Bold))
        self.mensagem_titulo.setAlignment(Qt.AlignCenter)
        
        self.mensagem_texto = QLabel()
        self.mensagem_texto.setFont(QFont("Arial", 16))
        self.mensagem_texto.setAlignment(Qt.AlignCenter)
        self.mensagem_texto.setWordWrap(True)
        self.mensagem_texto.setStyleSheet("color: #ecf0f1; line-height: 1.5;")
        
        mensagem_layout.addWidget(self.mensagem_titulo)
        mensagem_layout.addWidget(self.mensagem_texto)
        
        # Botão para jogar novamente
        self.btn_reiniciar = QPushButton("JOGAR NOVAMENTE")
        self.btn_reiniciar.setFont(QFont("Arial", 18, QFont.Bold))
        self.btn_reiniciar.setMinimumHeight(60)
        self.btn_reiniciar.setCursor(Qt.PointingHandCursor)
        
        # Estilo do botão
        self.btn_reiniciar.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border-radius: 10px;
                border: none;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QPushButton:pressed {
                background-color: #a93226;
            }
        """)
        
        layout.addStretch()
        layout.addWidget(self.titulo_resultado)
        layout.addWidget(card_pontuacao)
        layout.addWidget(card_mensagem)
        layout.addWidget(self.btn_reiniciar)
        layout.addStretch()
        
        self.setLayout(layout)
    
    def mostrar_resultado(self, acertos, total):
        pontuacao = int((acertos / total) * 100)
        
        # Atualizar labels de pontuação
        self.pontuacao_label.setText(f"{acertos}/{total}")
        self.porcentagem_label.setText(f"{pontuacao}% de acerto")
        
        # Definir cor e mensagem baseada na pontuação
        if pontuacao >= 90:
            cor = "#27ae60"
            icone = "🏆"
            titulo = "EXCELENTE!"
            mensagem = "Você demonstrou um conhecimento bíblico excepcional! Continue aprofundando-se na Palavra de Deus."
        elif pontuacao >= 70:
            cor = "#3498db"
            icone = "⭐"
            titulo = "MUITO BOM!"
            mensagem = "Seu conhecimento bíblico é muito bom! Continue estudando as Escrituras para crescer na fé."
        elif pontuacao >= 50:
            cor = "#f39c12"
            icone = "📖"
            titulo = "BOM TRABALHO!"
            mensagem = "Você tem uma boa base bíblica. Que tal estudar mais para aumentar seu conhecimento?"
        else:
            cor = "#e74c3c"
            icone = "🙏"
            titulo = "CONTINUE ESTUDANDO!"
            mensagem = "Não desanime! Cada momento dedicado à Palavra de Deus é valioso. Continue se alimentando das Escrituras."
        
        # Aplicar cores
        self.pontuacao_label.setStyleSheet(f"color: {cor};")
        self.porcentagem_label.setStyleSheet(f"color: {cor};")
        self.mensagem_titulo.setText(f"{icone} {titulo}")
        self.mensagem_titulo.setStyleSheet(f"color: {cor};")
        self.mensagem_texto.setText(mensagem)

class QuizBiblico(QMainWindow):
    def __init__(self):
        super().__init__()
        self.perguntas = PERGUNTAS_BIBLICAS.copy()
        self.acertos = 0
        self.pergunta_atual = 0
        self.total_perguntas = 10
        self.indices_perguntas = []
        
        self.initUI()
        self.mostrar_tela_inicial()
    
    def initUI(self):
        self.setWindowTitle("Quiz Bíblico - Modo Escuro")
        self.setGeometry(100, 100, 900, 700)
        
        # Configurar palette para modo escuro
        dark_palette = QPalette()
        dark_palette.setColor(QPalette.Window, QColor(25, 35, 45))
        dark_palette.setColor(QPalette.WindowText, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.Base, QColor(35, 45, 55))
        dark_palette.setColor(QPalette.AlternateBase, QColor(45, 55, 65))
        dark_palette.setColor(QPalette.ToolTipBase, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.ToolTipText, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.Text, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.Button, QColor(45, 55, 65))
        dark_palette.setColor(QPalette.ButtonText, QColor(220, 220, 220))
        dark_palette.setColor(QPalette.BrightText, Qt.red)
        dark_palette.setColor(QPalette.Link, QColor(42, 130, 218))
        dark_palette.setColor(QPalette.Highlight, QColor(42, 130, 218))
        dark_palette.setColor(QPalette.HighlightedText, Qt.black)
        
        self.setPalette(dark_palette)
        
        # Widget central e layout principal
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # Layout principal
        self.layout_principal = QVBoxLayout(self.central_widget)
        self.layout_principal.setContentsMargins(0, 0, 0, 0)
        self.layout_principal.setSpacing(0)
        
        # Barra de título
        self.barra_titulo = QWidget()
        self.barra_titulo.setFixedHeight(70)
        self.barra_titulo.setStyleSheet("""
            background-color: #1a252f;
            border-bottom: 2px solid #3498db;
        """)
        
        layout_titulo = QHBoxLayout(self.barra_titulo)
        layout_titulo.setContentsMargins(20, 0, 20, 0)
        
        titulo = QLabel("QUIZ BÍBLICO")
        titulo.setFont(QFont("Arial", 20, QFont.Bold))
        titulo.setStyleSheet("color: #ecf0f1;")
        
        self.versiculo_label = QLabel("'A tua palavra é lâmpada que ilumina os meus passos' - Salmo 119:105")
        self.versiculo_label.setFont(QFont("Arial", 10))
        self.versiculo_label.setStyleSheet("color: #7f8c8d; font-style: italic;")
        
        layout_titulo.addWidget(titulo)
        layout_titulo.addStretch()
        layout_titulo.addWidget(self.versiculo_label)
        
        # Widget empilhado para as telas
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setStyleSheet("background-color: #1a252f;")
        
        # Criar as telas
        self.tela_inicial = TelaInicial()
        self.tela_pergunta = TelaPergunta()
        self.tela_resultado = TelaResultado()

        # Conectar sinal do grupo de alternativas ao slot do Quiz
        try:
            self.tela_pergunta.alternativas_group.buttonClicked.connect(self.habilitar_botao_confirmar)
        except Exception:
            pass
        
        # Adicionar telas ao widget empilhado
        self.stacked_widget.addWidget(self.tela_inicial)
        self.stacked_widget.addWidget(self.tela_pergunta)
        self.stacked_widget.addWidget(self.tela_resultado)
        
        # Conectar sinais
        self.tela_inicial.btn_iniciar.clicked.connect(self.iniciar_quiz)
        self.tela_pergunta.btn_confirmar.clicked.connect(self.verificar_resposta)
        self.tela_resultado.btn_reiniciar.clicked.connect(self.reiniciar_quiz)
        
        # Adicionar widgets ao layout principal
        self.layout_principal.addWidget(self.barra_titulo)
        self.layout_principal.addWidget(self.stacked_widget)
        
        # Aplicar estilo global
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1a252f;
            }
            QMessageBox {
                background-color: #2c3e50;
                color: #ecf0f1;
            }
            QMessageBox QLabel {
                color: #ecf0f1;
            }
            QMessageBox QPushButton {
                background-color: #3498db;
                color: white;
                padding: 8px 16px;
                border-radius: 5px;
                border: none;
                font-weight: bold;
            }
            QMessageBox QPushButton:hover {
                background-color: #2980b9;
            }
        """)
    
    def mostrar_tela_inicial(self):
        self.stacked_widget.setCurrentWidget(self.tela_inicial)
    
    def iniciar_quiz(self):
        # Reiniciar variáveis do quiz
        self.acertos = 0
        self.pergunta_atual = 0
        
        # Selecionar perguntas aleatórias
        total_disponivel = len(self.perguntas)
        if total_disponivel >= self.total_perguntas:
            self.indices_perguntas = random.sample(range(total_disponivel), self.total_perguntas)
        else:
            self.indices_perguntas = list(range(total_disponivel))
            # Se não houver perguntas suficientes, repetir algumas
            while len(self.indices_perguntas) < self.total_perguntas:
                self.indices_perguntas.append(random.randint(0, total_disponivel - 1))
        
        # Ir para a primeira pergunta
        self.mostrar_proxima_pergunta()
    
    def mostrar_proxima_pergunta(self):
        if self.pergunta_atual < self.total_perguntas:
            # Obter índice da pergunta atual
            idx = self.indices_perguntas[self.pergunta_atual]
            pergunta_data = self.perguntas[idx]
            
            # Atualizar contador
            self.tela_pergunta.contador_label.setText(f"Pergunta {self.pergunta_atual + 1} de {self.total_perguntas}")
            self.tela_pergunta.pontuacao_label.setText(f"Pontuação: {self.acertos}")
            
            # Definir pergunta
            self.tela_pergunta.pergunta_label.setText(pergunta_data["pergunta"])
            
            # Atualizar versículo na barra de título
            self.versiculo_label.setText(pergunta_data["versiculo"])
            
            # Embaralhar alternativas (mas lembrar qual é a correta)
            alternativas = pergunta_data["alternativas"].copy()
            indice_correto = pergunta_data["resposta_correta"]
            resposta_correta = alternativas[indice_correto]
            
            # Embaralhar as alternativas
            indices = list(range(len(alternativas)))
            random.shuffle(indices)
            
            # Reorganizar alternativas
            alternativas_embaralhadas = [alternativas[i] for i in indices]
            
            # Encontrar o novo índice da resposta correta
            novo_indice_correto = indices.index(indice_correto)
            
            # Atualizar botões de rádio com as alternativas
            self.tela_pergunta.atualizar_alternativas(alternativas_embaralhadas)
            
            # Armazenar informações da pergunta
            self.resposta_correta = resposta_correta
            self.indice_correto = novo_indice_correto
            self.explicacao = pergunta_data["explicacao"]
            self.versiculo = pergunta_data["versiculo"]
            
            # Desabilitar botão de confirmar (nenhuma alternativa selecionada)
            self.tela_pergunta.btn_confirmar.setEnabled(False)
            
            # O grupo `alternativas_group` já está conectado ao slot para
            # habilitar o botão de confirmação, não é necessário conectar por rádio.
            
            # Mudar para a tela de pergunta
            self.stacked_widget.setCurrentWidget(self.tela_pergunta)
        else:
            # Se terminou as perguntas, mostrar resultado
            self.mostrar_resultado()
    
    def habilitar_botao_confirmar(self):
        # Habilitar o botão de confirmar quando uma alternativa for selecionada
        self.tela_pergunta.btn_confirmar.setEnabled(True)
    
    def verificar_resposta(self):
        # Verificar qual alternativa foi selecionada
        resposta_selecionada_idx = self.tela_pergunta.alternativas_group.checkedId()
        
        if resposta_selecionada_idx == -1:
            # Se nenhuma foi selecionada, mostrar mensagem
            msg = QMessageBox(self)
            msg.setWindowTitle("Atenção")
            msg.setText("Por favor, selecione uma alternativa antes de confirmar.")
            msg.setIcon(QMessageBox.Warning)
            msg.exec()
            return
        
        # Verificar se a resposta está correta
        if resposta_selecionada_idx == self.indice_correto:
            self.acertos += 1
            titulo_msg = "✓ Resposta Correta!"
            estilo_titulo = "color: #2ecc71; font-size: 18px; font-weight: bold;"
            estilo_texto = "color: #ecf0f1; font-size: 14px;"
        else:
            titulo_msg = "✗ Resposta Incorreta"
            estilo_titulo = "color: #e74c3c; font-size: 18px; font-weight: bold;"
            estilo_texto = "color: #ecf0f1; font-size: 14px;"
        
        # Mostrar mensagem com explicação
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Resultado")
        
        mensagem = f"<div style='{estilo_titulo}'>{titulo_msg}</div><br>"
        mensagem += f"<div style='{estilo_texto}'><b>Resposta correta:</b> {self.resposta_correta}</div><br>"
        mensagem += f"<div style='{estilo_texto}'>{self.explicacao}</div><br>"
        mensagem += f"<div style='color: #3498db; font-style: italic; font-size: 13px;'>{self.versiculo}</div>"
        
        msg_box.setText(mensagem)
        msg_box.setTextFormat(Qt.RichText)
        
        # Não é necessário desconectar sinais individuais do rádio;
        # o `QButtonGroup` gerencia os eventos de seleção.
        
        # Avançar para a próxima pergunta após fechar a mensagem
        msg_box.finished.connect(self.avancar_pergunta)
        msg_box.exec()
    
    def avancar_pergunta(self, _):
        self.pergunta_atual += 1
        self.mostrar_proxima_pergunta()
    
    def mostrar_resultado(self):
        self.tela_resultado.mostrar_resultado(self.acertos, self.total_perguntas)
        self.stacked_widget.setCurrentWidget(self.tela_resultado)
        self.versiculo_label.setText("'Examinais as Escrituras, porque vós cuidais ter nelas a vida eterna' - João 5:39")
    
    def reiniciar_quiz(self):
        self.mostrar_tela_inicial()

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    janela = QuizBiblico()
    janela.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()