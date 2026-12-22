from qgis.core import QgsSettings
from qgis.PyQt.QtWidgets import (
    QAction,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLineEdit,
)

MENU = "EcoBank QGIS"
# 제공처마다 인증키가 다르므로 따로 저장한다.
KEY_FIELDS = (
    ("ecobank_qgis/key_ecobank", "에코뱅크 인증키"),
    ("ecobank_qgis/key_datagokr", "공공데이터포털 인증키"),
)


class KeyDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("인증키 설정")
        self.settings = QgsSettings()
        self.edits = {}

        layout = QFormLayout(self)
        for name, label in KEY_FIELDS:
            edit = QLineEdit(self.settings.value(name, "", type=str))
            edit.setEchoMode(QLineEdit.EchoMode.Password)
            layout.addRow(label, edit)
            self.edits[name] = edit

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)

    def accept(self):
        for name, edit in self.edits.items():
            self.settings.setValue(name, edit.text().strip())
        super().accept()


class EcoBankPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.key_action = None

    def initGui(self):
        self.key_action = QAction("인증키 설정", self.iface.mainWindow())
        self.key_action.triggered.connect(self.open_key_dialog)
        self.iface.addPluginToWebMenu(MENU, self.key_action)

    def unload(self):
        self.iface.removePluginWebMenu(MENU, self.key_action)

    def open_key_dialog(self):
        KeyDialog(self.iface.mainWindow()).exec()
