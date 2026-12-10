import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QLabel,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
from GUI.worker import VoiceTypeWorker

class VoiceTypeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("VoiceType")
        self.setFixedSize(500, 450)
        self.worker = None

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        title = QLabel("VoiceType - AI Voice Dictation")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        layout.addWidget(QLabel("Select Formatting Mode"))
        self.mode_selector = QComboBox()
        self.mode_selector.addItems(["General", "Email", "Chat"])
        layout.addWidget(self.mode_selector)

        self.status_label = QLabel("Stopped")
        layout.addWidget(self.status_label)

        self.start_button = QPushButton("Start")
        self.start_button.clicked.connect(self.start_voice_type)
        layout.addWidget(self.start_button)

        self.stop_button = QPushButton("Stop")
        self.stop_button.clicked.connect(self.stop_voice_type)
        self.stop_button.setEnabled(False) 
        layout.addWidget(self.stop_button)

        layout.addWidget(QLabel("Latest Transcription"))
        self.transcription_display = QTextEdit()
        self.transcription_display.setReadOnly(True)
        self.transcription_display.setPlaceholderText("Your transcription will appear here...")
        layout.addWidget(self.transcription_display)

    def start_voice_type(self):
        mode = self.mode_selector.currentText().lower()
        self.worker = VoiceTypeWorker(mode)

        self.worker.status_changed.connect(self.update_status)
        self.worker.transcription_finished.connect(self.show_transcription)
        self.worker.error_occurred.connect(self.show_error)
        self.worker.finished.connect(self.reset_buttons)
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.mode_selector.setEnabled(False)
        self.status_label.setText("Running...")

        self.worker.start()

    def stop_voice_type(self):
        if self.worker and self.worker.isRunning():
            self.status_label.setText("Stopping...")
            self.stop_button.setEnabled(False)
            self.worker.stop()

    def update_status(self, message):
        self.status_label.setText(message)

    def show_transcription(self, text):
        self.transcription_display.setPlainText(text)
        self.status_label.setText("Done")

    def show_error(self, error):
        self.status_label.setText("Error: " + error)

    def reset_buttons(self):
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.mode_selector.setEnabled(True)
        if not self.status_label.text().startswith("Error:"):
            self.status_label.setText("Stopped")

    def closeEvent(self, event):
        if self.worker and self.worker.isRunning():
            self.worker.stop()
            self.worker.wait()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VoiceTypeWindow()
    window.show()
    sys.exit(app.exec())