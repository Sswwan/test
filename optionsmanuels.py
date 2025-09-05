from PySide6.QtWidgets import QWidget, QHBoxLayout, QGridLayout

from ui.lib.customwidgets.pushbutton import CustomPushButton


class OptionsManuels(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent

        entete = self.gen_entete()
        page = QGridLayout(self)
        page.addWidget(entete)

    def gen_entete(self):
        contenant = QWidget()
        contenant.setMaximumHeight(100)
        layout = QHBoxLayout(contenant)
        layout.addStretch(1)
        retour = CustomPushButton("Retour")
        retour.send_text.connect(self.goto_parent)
        layout.addWidget(retour)
        return contenant

    def goto_parent(self, text):
        if text == "Retour":
            self.parent.goto_page(1)