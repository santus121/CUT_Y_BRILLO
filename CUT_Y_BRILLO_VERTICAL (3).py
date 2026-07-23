import sys, os, io, fitz
from PIL import Image, ImageEnhance
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QRadioButton, QButtonGroup, QProgressBar, QFileDialog, QMessageBox,
    QSpinBox, QSlider, QTabWidget, QGroupBox, QSizePolicy, QFrame, QScrollArea
)
from PyQt5.QtCore import Qt, QObject, QThread, pyqtSignal, QPoint
from PyQt5.QtGui import QPixmap, QImage

# ══════════════════════════════════════════════
#  ESTILO
# ══════════════════════════════════════════════
STYLE_LIGHT = """
QWidget {
    background-color: #F8F9FB;
    color: #1E2130;
    font-family: 'Segoe UI', Arial;
    font-size: 10.5pt;
}
QScrollArea { border: none; background: transparent; }
QScrollArea > QWidget > QWidget { background: transparent; }
QTabWidget::pane {
    border: 1.5px solid #DDE3EE;
    border-radius: 10px;
    background: #F8F9FB;
    top: -1px;
}
QTabBar::tab {
    background: #EEF1F8; color: #5A6480;
    border-radius: 8px 8px 0 0;
    padding: 10px 28px; font-weight: 600; font-size: 10pt; margin-right: 4px;
}
QTabBar::tab:selected { background: #4361EE; color: #FFFFFF; }
QGroupBox {
    border: 1.5px solid #DDE3EE; border-radius: 10px;
    margin-top: 16px; padding: 12px 10px 10px 10px; background: #FFFFFF;
}
QGroupBox::title {
    subcontrol-origin: margin; left: 14px; top: 0px;
    color: #6B7799; font-weight: 700; font-size: 9pt;
    text-transform: uppercase; letter-spacing: 1px;
}
QPushButton {
    background-color: #4361EE; color: #FFFFFF; border: none;
    border-radius: 8px; padding: 9px 20px; font-weight: 600;
    font-size: 10pt; min-width: 110px;
}
QPushButton:hover   { background-color: #3451D1; }
QPushButton:pressed { background-color: #2C41B8; }
QPushButton:disabled { background-color: #B8C0D8; color: #8890AA; }
QPushButton#btn_sec {
    background-color: #EEF1F8; color: #4361EE; border: 1.5px solid #C5CEE8;
}
QPushButton#btn_sec:hover { background-color: #DDE3F5; }
QPushButton#btn_nav {
    background-color: #EEF1F8; color: #4361EE; border: 1.5px solid #C5CEE8;
    min-width: 36px; max-width: 36px; padding: 6px 0px;
    font-size: 13pt; font-weight: 700;
}
QPushButton#btn_nav:hover { background-color: #DDE3F5; }
QPushButton#btn_toggle_off {
    background-color: #FEF3C7; color: #92400E; border: 1.5px solid #FDE68A;
}
QPushButton#btn_toggle_on {
    background-color: #D1FAE5; color: #065F46; border: 1.5px solid #6EE7B7;
}
QPushButton#btn_mono, QPushButton#btn_gray {
    background-color: #1F2937; color: #FFFFFF; border: none;
    border-radius: 8px; padding: 9px 14px; font-weight: 700;
    font-size: 10pt; min-width: 0px;
}
QPushButton#btn_mono:hover, QPushButton#btn_gray:hover   { background-color: #111827; }
QPushButton#btn_mono:pressed, QPushButton#btn_gray:pressed { background-color: #030712; }
QPushButton#btn_mono:checked, QPushButton#btn_gray:checked {
    background-color: #059669; color: #FFFFFF;
}
QPushButton#btn_mono:checked:hover, QPushButton#btn_gray:checked:hover {
    background-color: #047857;
}
QProgressBar {
    border: none; border-radius: 6px; background: #E8ECF5;
    height: 14px; text-align: center; font-size: 8.5pt; color: #6B7799;
}
QProgressBar::chunk {
    border-radius: 6px;
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #4361EE,stop:1 #7C3AED);
}
QSlider::groove:horizontal { height: 6px; background: #DDE3EE; border-radius: 3px; }
QSlider::handle:horizontal {
    background: #4361EE; border: 2px solid #FFFFFF;
    width: 18px; height: 18px; margin: -6px 0; border-radius: 9px;
}
QSlider::sub-page:horizontal { background: #4361EE; border-radius: 3px; }
QSpinBox {
    border: 1.5px solid #DDE3EE; border-radius: 7px;
    padding: 5px 8px; background: #FFFFFF; min-width: 65px; font-size: 10.5pt;
}
QFrame#sep { background: #DDE3EE; max-height: 1px; }
QLabel#lbl_titulo { font-size: 16pt; font-weight: 700; color: #1E2130; }
QLabel#lbl_sub    { font-size: 9.5pt; color: #6B7799; }
QLabel#lbl_pagina {
    font-size: 10pt; font-weight: 600; color: #4361EE;
    background: #EEF1F8; border-radius: 6px; padding: 4px 12px;
}
QLabel#lbl_estado { font-size: 9pt; color: #6B7799; padding: 2px 0; }
"""

STYLE_DARK = """
QWidget {
    background-color: #111827;
    color: #F9FAFB;
    font-family: 'Segoe UI', Arial;
    font-size: 10.5pt;
}
QScrollArea { border: none; background: transparent; }
QScrollArea > QWidget > QWidget { background: transparent; }
QTabWidget::pane {
    border: 1.5px solid #374151;
    border-radius: 10px;
    background: #1F2937;
    top: -1px;
}
QTabBar::tab {
    background: #374151; color: #D1D5DB;
    border-radius: 8px 8px 0 0;
    padding: 10px 28px; font-weight: 600; font-size: 10pt; margin-right: 4px;
}
QTabBar::tab:selected { background: #3B82F6; color: #FFFFFF; }
QGroupBox {
    border: 1.5px solid #374151; border-radius: 10px;
    margin-top: 16px; padding: 12px 10px 10px 10px; background: #1F2937;
}
QGroupBox::title {
    subcontrol-origin: margin; left: 14px; top: 0px;
    color: #9CA3AF; font-weight: 700; font-size: 9pt;
    text-transform: uppercase; letter-spacing: 1px;
}
QPushButton {
    background-color: #3B82F6; color: #FFFFFF; border: none;
    border-radius: 8px; padding: 9px 20px; font-weight: 600;
    font-size: 10pt; min-width: 110px;
}
QPushButton:hover   { background-color: #2563EB; }
QPushButton:pressed { background-color: #1D4ED8; }
QPushButton:disabled { background-color: #4B5563; color: #9CA3AF; }
QPushButton#btn_sec {
    background-color: #374151; color: #60A5FA; border: 1.5px solid #4B5563;
}
QPushButton#btn_sec:hover { background-color: #4B5563; }
QPushButton#btn_nav {
    background-color: #374151; color: #60A5FA; border: 1.5px solid #4B5563;
    min-width: 36px; max-width: 36px; padding: 6px 0px;
    font-size: 13pt; font-weight: 700;
}
QPushButton#btn_nav:hover { background-color: #4B5563; }
QPushButton#btn_toggle_off {
    background-color: #78350F; color: #FCD34D; border: 1.5px solid #D97706;
}
QPushButton#btn_toggle_on {
    background-color: #064E3B; color: #A7F3D0; border: 1.5px solid #059669;
}
QPushButton#btn_mono, QPushButton#btn_gray {
    background-color: #374151; color: #FFFFFF; border: none;
    border-radius: 8px; padding: 9px 14px; font-weight: 700;
    font-size: 10pt; min-width: 0px;
}
QPushButton#btn_mono:hover, QPushButton#btn_gray:hover   { background-color: #4B5563; }
QPushButton#btn_mono:pressed, QPushButton#btn_gray:pressed { background-color: #1F2937; }
QPushButton#btn_mono:checked, QPushButton#btn_gray:checked {
    background-color: #059669; color: #FFFFFF;
}
QPushButton#btn_mono:checked:hover, QPushButton#btn_gray:checked:hover {
    background-color: #047857;
}
QProgressBar {
    border: none; border-radius: 6px; background: #374151;
    height: 14px; text-align: center; font-size: 8.5pt; color: #9CA3AF;
}
QProgressBar::chunk {
    border-radius: 6px;
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #3B82F6,stop:1 #8B5CF6);
}
QSlider::groove:horizontal { height: 6px; background: #374151; border-radius: 3px; }
QSlider::handle:horizontal {
    background: #3B82F6; border: 2px solid #FFFFFF;
    width: 18px; height: 18px; margin: -6px 0; border-radius: 9px;
}
QSlider::sub-page:horizontal { background: #3B82F6; border-radius: 3px; }
QSpinBox {
    border: 1.5px solid #4B5563; border-radius: 7px;
    padding: 5px 8px; background: #1F2937; color: #F9FAFB; min-width: 65px; font-size: 10.5pt;
}
QFrame#sep { background: #374151; max-height: 1px; }
QLabel#lbl_titulo { font-size: 16pt; font-weight: 700; color: #F9FAFB; }
QLabel#lbl_sub    { font-size: 9.5pt; color: #9CA3AF; }
QLabel#lbl_pagina {
    font-size: 10pt; font-weight: 600; color: #60A5FA;
    background: #374151; border-radius: 6px; padding: 4px 12px;
}
QLabel#lbl_estado { font-size: 9pt; color: #9CA3AF; padding: 2px 0; }
"""

STYLE = STYLE_LIGHT

# ══════════════════════════════════════════════
#  HELPERS
# ══════════════════════════════════════════════
def fitz_pixmap_to_pil(pix):
    mode = "RGBA" if pix.alpha else "RGB"
    return Image.frombytes(mode, [pix.width, pix.height], pix.samples)

def pil_to_qpixmap(img):
    buf = io.BytesIO()
    img.convert("RGB").save(buf, format="PNG")
    return QPixmap.fromImage(QImage.fromData(buf.getvalue()))

def enhance_pil(img, brightness=1.0, contrast=1.0):
    img = ImageEnhance.Brightness(img).enhance(brightness)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    return img

def enhance_images_in_doc(doc, brightness=1.0, contrast=1.0):
    for pno in range(doc.page_count):
        page = doc.load_page(pno)
        for info in page.get_images(full=True):
            xref = info[0]
            try:
                d   = doc.extract_image(xref)
                img = Image.open(io.BytesIO(d["image"])).convert("RGBA")
                img = enhance_pil(img, brightness, contrast)
                buf = io.BytesIO(); img.save(buf, format="PNG")
                doc.update_image(xref, stream=buf.getvalue())
            except Exception:
                continue

def remove_dark_rects(page):
    area = page.rect.width * page.rect.height
    for d in page.get_drawings():
        if d.get("type") == "rect" and d.get("fill"):
            r, g, b = d["fill"][:3]
            rect = fitz.Rect(d["rect"])
            if (r+g+b)/3 < 0.25 and rect.width*rect.height > area*0.4:
                page.add_redact_annot(rect, fill=(1,1,1))
    page.apply_redactions()

# ══════════════════════════════════════════════
#  WORKERS
# ══════════════════════════════════════════════
class CropWorker(QObject):
    progreso  = pyqtSignal(int)
    terminado = pyqtSignal(str)
    error     = pyqtSignal(str)

    def __init__(self, entrada, salida, modo, p_ini, p_fin, enhance=False, crop_pct=0.5):
        super().__init__()
        self.entrada = entrada; self.salida = salida
        self.modo = modo; self.p_ini = p_ini; self.p_fin = p_fin
        self.enhance = enhance
        self.crop_pct = crop_pct

    def run(self):
        try:
            doc_in = fitz.open(self.entrada)
        except Exception as e:
            self.error.emit(str(e)); return
        if self.enhance:
            enhance_images_in_doc(doc_in)
            for i in range(doc_in.page_count):
                remove_dark_rects(doc_in.load_page(i))
        doc_out = fitz.open()
        ini = max(0, self.p_ini - 1)
        fin = min(doc_in.page_count, self.p_fin)
        try:
            for i in range(doc_in.page_count):
                page = doc_in.load_page(i); rect = page.rect
                if ini <= i < fin:
                    if self.modo == "horizontal":
                        m = rect.height * self.crop_pct
                        partes = [fitz.Rect(rect.x0,rect.y0,rect.x1,rect.y0+m),
                                  fitz.Rect(rect.x0,rect.y0+m,rect.x1,rect.y1)]
                    else:
                        m = rect.width * self.crop_pct
                        partes = [fitz.Rect(rect.x0,rect.y0,rect.x0+m,rect.y1),
                                  fitz.Rect(rect.x0+m,rect.y0,rect.x1,rect.y1)]
                    for p in partes:
                        n = doc_out.new_page(width=p.width, height=p.height)
                        n.show_pdf_page(fitz.Rect(0,0,p.width,p.height), doc_in, i, clip=p)
                else:
                    n = doc_out.new_page(width=rect.width, height=rect.height)
                    n.show_pdf_page(fitz.Rect(0,0,rect.width,rect.height), doc_in, i)
                self.progreso.emit(i + 1)
            doc_out.save(self.salida, garbage=3, deflate=True)
            doc_in.close(); doc_out.close()
            self.terminado.emit(self.salida)
        except Exception as e:
            self.error.emit(str(e))


class AdjustWorker(QObject):
    progreso  = pyqtSignal(int)
    terminado = pyqtSignal(str)
    error     = pyqtSignal(str)

    def __init__(self, entrada, salida, brightness=1.0, contrast=1.0, monochrome=False, grayscale=False):
        super().__init__()
        self.entrada = entrada; self.salida = salida
        self.brightness = brightness; self.contrast = contrast
        self.monochrome = monochrome
        self.grayscale = grayscale

    def run(self):
        try:
            doc_in = fitz.open(self.entrada)
        except Exception as e:
            self.error.emit(str(e)); return
        try:
            doc_out = fitz.open()
            for i in range(doc_in.page_count):
                page = doc_in.load_page(i)
                pix  = page.get_pixmap(matrix=fitz.Matrix(2,2), alpha=False)
                img  = enhance_pil(fitz_pixmap_to_pil(pix), self.brightness, self.contrast)
                if self.monochrome:
                    img = img.convert("L").point(lambda x: 255 if x > 128 else 0, "1").convert("RGB")
                elif self.grayscale:
                    img = img.convert("L").convert("RGB")
                buf  = io.BytesIO(); img.save(buf, format="PNG")
                rect = page.rect
                n    = doc_out.new_page(width=rect.width, height=rect.height)
                n.insert_image(rect, stream=buf.getvalue())
                self.progreso.emit(i + 1)
            doc_out.save(self.salida, garbage=3, deflate=True)
            doc_in.close(); doc_out.close()
            self.terminado.emit(self.salida)
        except Exception as e:
            self.error.emit(str(e))

# ══════════════════════════════════════════════
#  OVERLAY  — ventana independiente sin parpadeo
#  El truco: el overlay mismo acepta drops, así
#  dragLeaveEvent de MainWindow nunca se dispara
#  mientras el cursor sigue dentro de la ventana.
# ══════════════════════════════════════════════
class DropOverlay(QWidget):
    def __init__(self, parent_win):
        super().__init__(None)          # sin padre → ventana top-level
        self._pw = parent_win

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        # El overlay acepta drops para que el sistema no
        # genere dragLeave falsos en la ventana principal
        self.setAcceptDrops(True)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(30, 30, 30, 30)

        self.lbl = QLabel("📄\n\nSUELTE EL PDF AQUÍ\n\nArrastre y suelte para cargar")
        self.lbl.setAlignment(Qt.AlignCenter)
        self.lbl.setStyleSheet("""
            QLabel {
                background-color: rgba(67, 97, 238, 220);
                color: white;
                font-size: 20px;
                font-weight: bold;
                border: 4px dashed white;
                border-radius: 18px;
                padding: 30px;
            }
        """)
        lay.addWidget(self.lbl)
        self.hide()

    def sync(self):
        self.setGeometry(self._pw.geometry())

    def show_over(self):
        self.sync()
        self.show()
        self.raise_()

    # El overlay recibe el drop y lo delega al padre
    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls():
            for u in e.mimeData().urls():
                if u.toLocalFile().lower().endswith(".pdf"):
                    e.acceptProposedAction(); return
        e.ignore()

    def dragLeaveEvent(self, e):
        # El cursor salió de la pantalla completa → ocultar
        self.hide()
        e.accept()

    def dropEvent(self, e):
        self.hide()
        for u in e.mimeData().urls():
            p = u.toLocalFile()
            if p.lower().endswith(".pdf"):
                self._pw.cargar_pdf(p)
                break

# ══════════════════════════════════════════════
#  SCROLL HELPER
# ══════════════════════════════════════════════
def make_scroll(inner):
    s = QScrollArea()
    s.setWidget(inner)
    s.setWidgetResizable(True)
    s.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    s.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
    return s

# ══════════════════════════════════════════════
#  WORKER — MONOCROMO
# ══════════════════════════════════════════════
class MonoWorker(QObject):
    progreso  = pyqtSignal(int)
    terminado = pyqtSignal()
    error     = pyqtSignal(str)

    def __init__(self, src, dst):
        super().__init__()
        self.src = src; self.dst = dst

    def run(self):
        try:
            doc_in  = fitz.open(self.src)
            doc_out = fitz.open()
            total   = doc_in.page_count
            for i, page in enumerate(doc_in):
                pix  = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                img  = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                # Negro puro: umbral 128 → 1-bit, luego convertir a RGB para PDF
                img_mono = img.convert("L").point(lambda x: 255 if x > 128 else 0, "1")
                img_rgb  = img_mono.convert("RGB")
                buf = io.BytesIO()
                img_rgb.save(buf, format="JPEG", quality=95)
                buf.seek(0)
                new_page = doc_out.new_page(width=page.rect.width, height=page.rect.height)
                new_page.insert_image(new_page.rect, stream=buf.read())
                self.progreso.emit(int((i + 1) / total * 100))
            doc_out.save(self.dst, garbage=4, deflate=True)
            doc_in.close(); doc_out.close()
            self.terminado.emit()
        except Exception as e:
            self.error.emit(str(e))

# ══════════════════════════════════════════════
#  CROP PREVIEW LABEL (DRAGGABLE LINE)
# ══════════════════════════════════════════════
class CropPreviewLabel(QLabel):
    cropPctChanged = pyqtSignal(float)

    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.crop_pct = 0.5
        self.mode = "vertical"
        self._dragging = False
        self.setMouseTracking(True)

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            pos = e.pos()
            near = False
            if self.mode == "vertical":
                x_line = int(self.width() * self.crop_pct)
                if abs(pos.x() - x_line) < 15:
                    near = True
            else:
                y_line = int(self.height() * self.crop_pct)
                if abs(pos.y() - y_line) < 15:
                    near = True

            if near:
                self._dragging = True
                self._update_drag(e.pos())
                e.accept()
                return
        super().mousePressEvent(e)

    def mouseMoveEvent(self, e):
        pos = e.pos()
        if self._dragging:
            self._update_drag(pos)
            e.accept()
            return

        near = False
        if self.mode == "vertical":
            x_line = int(self.width() * self.crop_pct)
            if abs(pos.x() - x_line) < 15:
                near = True
        else:
            y_line = int(self.height() * self.crop_pct)
            if abs(pos.y() - y_line) < 15:
                near = True

        if near:
            if self.mode == "vertical":
                self.setCursor(Qt.SplitHCursor)
            else:
                self.setCursor(Qt.SplitVCursor)
        else:
            self.setCursor(Qt.ArrowCursor)

        super().mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton and self._dragging:
            self._dragging = False
            self.setCursor(Qt.ArrowCursor)
            e.accept()
            return
        super().mouseReleaseEvent(e)

    def _update_drag(self, pos):
        if self.mode == "vertical":
            pct = pos.x() / max(1, self.width())
        else:
            pct = pos.y() / max(1, self.height())
        pct = max(0.05, min(0.95, pct))
        self.crop_pct = pct
        self.cropPctChanged.emit(pct)

# ══════════════════════════════════════════════
#  PANNING SCROLL AREA
# ══════════════════════════════════════════════
class PanningScrollArea(QScrollArea):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.setCursor(Qt.OpenHandCursor)
        self._dragging = False
        self._last_mouse_pos = QPoint()

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._dragging = True
            self._last_mouse_pos = e.pos()
            self.setCursor(Qt.ClosedHandCursor)
            e.accept()
        else:
            super().mousePressEvent(e)

    def mouseMoveEvent(self, e):
        if self._dragging:
            delta = e.pos() - self._last_mouse_pos
            self._last_mouse_pos = e.pos()
            h_bar = self.horizontalScrollBar()
            v_bar = self.verticalScrollBar()
            h_bar.setValue(h_bar.value() - delta.x())
            v_bar.setValue(v_bar.value() - delta.y())
            e.accept()
        else:
            super().mouseMoveEvent(e)

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._dragging = False
            self.setCursor(Qt.OpenHandCursor)
            e.accept()
        else:
            super().mouseReleaseEvent(e)

# ══════════════════════════════════════════════
#  VENTANA PRINCIPAL
# ══════════════════════════════════════════════
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PDF — Recortar y Ajustar Brillo")
        self.setMinimumSize(1100, 700)
        self.resize(1280, 820)
        self.archivo_pdf    = ""
        self.crop_thread    = None
        self.adjust_thread  = None
        self._aj_total_pag  = 0
        self._aj_pag_actual = 1
        self._rec_total_pag = 0
        self._rec_pag_actual = 1
        self.setAcceptDrops(True)
        self.overlay = DropOverlay(self)
        self._build_ui()

    def _toggle_theme(self):
        is_dark = self.btn_theme.text() == "☀️ Modo Claro"
        if is_dark:
            self.btn_theme.setText("🌙 Modo Oscuro")
            QApplication.instance().setStyleSheet(STYLE_LIGHT)
        else:
            self.btn_theme.setText("☀️ Modo Claro")
            QApplication.instance().setStyleSheet(STYLE_DARK)

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(22, 18, 22, 18)
        root.setSpacing(14)

        header_layout = QHBoxLayout()
        text_layout = QVBoxLayout()

        t = QLabel("PDF — Recortar y Ajustar Brillo"); t.setObjectName("lbl_titulo")
        s = QLabel("Arrastre un PDF a esta ventana, o use el botón 'Abrir PDF' en cada pestaña")
        s.setObjectName("lbl_sub")
        text_layout.addWidget(t); text_layout.addWidget(s)
        header_layout.addLayout(text_layout)
        header_layout.addStretch()

        self.btn_theme = QPushButton("🌙 Modo Oscuro")
        self.btn_theme.setObjectName("btn_sec")
        self.btn_theme.setFixedWidth(140)
        self.btn_theme.clicked.connect(self._toggle_theme)
        header_layout.addWidget(self.btn_theme)
        root.addLayout(header_layout)

        sep = QFrame(); sep.setObjectName("sep"); sep.setFrameShape(QFrame.HLine)
        root.addWidget(sep)

        self.tabs = QTabWidget()
        self.tabs.addTab(make_scroll(self._build_recortar()), "  ✂  Recortar")
        self.tabs.addTab(make_scroll(self._build_ajustar()),  "  ☀  Brillo / Contraste")
        root.addWidget(self.tabs)

    # ── PESTAÑA RECORTAR ───────────────────────
    def _build_recortar(self):
        w = QWidget()
        # Layout horizontal principal: herramientas | vista previa
        main_h = QHBoxLayout(w)
        main_h.setContentsMargins(16, 16, 16, 24)
        main_h.setSpacing(16)

        # ── Panel izquierdo (herramientas) ──
        left_w = QWidget()
        lay = QVBoxLayout(left_w)
        lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(14)
        left_w.setFixedWidth(390)

        g = QGroupBox("Archivo PDF"); gl = QHBoxLayout(g)
        self.lbl_file_rec = QLabel("Ningún archivo seleccionado")
        self.lbl_file_rec.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        btn = QPushButton("Abrir PDF"); btn.setObjectName("btn_sec")
        btn.setFixedWidth(130); btn.clicked.connect(self._sel_rec)
        gl.addWidget(self.lbl_file_rec); gl.addWidget(btn)
        lay.addWidget(g)

        g2 = QGroupBox("Opciones de recorte"); gl2 = QVBoxLayout(g2)
        f1 = QVBoxLayout()
        f1.addWidget(QLabel("Dirección del corte:"))
        self.radio_vert  = QRadioButton("  Vertical  (izquierda / derecha)")
        self.radio_horiz = QRadioButton("  Horizontal  (arriba / abajo)")
        self.radio_vert.setChecked(True)
        self.radio_vert.toggled.connect(lambda: self._preview_rec_auto())
        grp = QButtonGroup(self)
        grp.addButton(self.radio_vert); grp.addButton(self.radio_horiz)
        f1.addWidget(self.radio_vert); f1.addWidget(self.radio_horiz)
        gl2.addLayout(f1)

        f2 = QHBoxLayout()
        f2.addWidget(QLabel("Desde:"))
        self.spin_ini = QSpinBox(); self.spin_ini.setMinimum(1)
        f2.addWidget(self.spin_ini)
        f2.addWidget(QLabel("  Hasta:"))
        self.spin_fin = QSpinBox(); self.spin_fin.setMinimum(1)
        f2.addWidget(self.spin_fin); f2.addStretch()
        gl2.addLayout(f2)

        self.btn_mejorar = QPushButton("Mejorar imágenes antes del recorte: OFF")
        self.btn_mejorar.setObjectName("btn_toggle_off")
        self.btn_mejorar.setCheckable(True)
        self.btn_mejorar.clicked.connect(self._toggle_mejorar)
        gl2.addWidget(self.btn_mejorar)

        self.btn_reset_corte = QPushButton("🎯  Centrar Línea de Corte")
        self.btn_reset_corte.setObjectName("btn_sec")
        self.btn_reset_corte.clicked.connect(self._reset_corte_linea)
        gl2.addWidget(self.btn_reset_corte)

        lay.addWidget(g2)

        # ── Navegación de páginas (recorte) ──
        g_nav_rec = QGroupBox("Navegación de páginas"); gl_nav_rec = QVBoxLayout(g_nav_rec)
        fn_rec = QHBoxLayout(); fn_rec.setSpacing(8)
        self.btn_rec_ant = QPushButton("◀"); self.btn_rec_ant.setObjectName("btn_nav")
        self.btn_rec_ant.clicked.connect(self._rec_pag_ant)
        self.lbl_rec_pag = QLabel("—"); self.lbl_rec_pag.setObjectName("lbl_pagina")
        self.lbl_rec_pag.setAlignment(Qt.AlignCenter); self.lbl_rec_pag.setFixedWidth(110)
        self.btn_rec_sig = QPushButton("▶"); self.btn_rec_sig.setObjectName("btn_nav")
        self.btn_rec_sig.clicked.connect(self._rec_pag_sig)
        fn_rec.addWidget(QLabel("Página:")); fn_rec.addWidget(self.btn_rec_ant)
        fn_rec.addWidget(self.lbl_rec_pag); fn_rec.addWidget(self.btn_rec_sig); fn_rec.addStretch()
        gl_nav_rec.addLayout(fn_rec)
        fi_rec = QHBoxLayout(); fi_rec.setSpacing(8)
        self.spin_ir_rec = QSpinBox(); self.spin_ir_rec.setMinimum(1); self.spin_ir_rec.setFixedWidth(70)
        btn_ir_rec = QPushButton("Ir a página"); btn_ir_rec.setObjectName("btn_sec")
        btn_ir_rec.setFixedHeight(32); btn_ir_rec.clicked.connect(self._rec_ir_pag)
        fi_rec.addWidget(self.spin_ir_rec); fi_rec.addWidget(btn_ir_rec); fi_rec.addStretch()
        gl_nav_rec.addLayout(fi_rec)
        lay.addWidget(g_nav_rec)

        fa = QVBoxLayout(); fa.setSpacing(10)
        b1 = QPushButton("Ver previsualización"); b1.setObjectName("btn_sec")
        b1.clicked.connect(self._preview_rec)
        b2 = QPushButton("Guardar PDF recortado"); b2.clicked.connect(self._guardar_rec)
        fa.addWidget(b1); fa.addWidget(b2)
        lay.addLayout(fa)

        g3 = QGroupBox("Progreso"); gl3 = QVBoxLayout(g3)
        self.progress_rec = QProgressBar(); self.progress_rec.setValue(0)
        self.lbl_estado_rec = QLabel("Listo"); self.lbl_estado_rec.setObjectName("lbl_estado")
        gl3.addWidget(self.progress_rec); gl3.addWidget(self.lbl_estado_rec)
        lay.addWidget(g3)
        lay.addStretch()

        main_h.addWidget(left_w)

        # ── Separador vertical ──
        vline = QFrame(); vline.setFrameShape(QFrame.VLine); vline.setObjectName("sep")
        main_h.addWidget(vline)

        # ── Panel derecho (vista previa grande) ──
        g4 = QGroupBox("Vista previa"); gl4 = QVBoxLayout(g4)
        self.preview_rec = CropPreviewLabel("Abra un PDF y presione 'Ver previsualización'")
        self.preview_rec.setAlignment(Qt.AlignCenter)
        self.preview_rec.setMinimumHeight(600)
        self.preview_rec.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.preview_rec.setStyleSheet(
            "border:1.5px dashed #C5CEE8;border-radius:8px;color:#9CA3AF;background:#FAFBFD;")
        self.preview_rec.cropPctChanged.connect(lambda pct: self._draw_crop_preview())
        gl4.addWidget(self.preview_rec)
        main_h.addWidget(g4, stretch=1)

        return w

    def _sel_rec(self):
        f, _ = QFileDialog.getOpenFileName(self, "Abrir PDF", "", "PDF (*.pdf)")
        if f: self.cargar_pdf(f)

    def _reset_corte_linea(self):
        self.preview_rec.crop_pct = 0.5
        self._preview_rec_auto()

    def _toggle_mejorar(self):
        on = self.btn_mejorar.isChecked()
        self.btn_mejorar.setText(
            "Mejorar imágenes antes del recorte: ON" if on
            else "Mejorar imágenes antes del recorte: OFF")
        self.btn_mejorar.setObjectName("btn_toggle_on" if on else "btn_toggle_off")
        self.btn_mejorar.setStyle(self.btn_mejorar.style())

    def _rec_upd_pag(self):
        self.lbl_rec_pag.setText(
            f"{self._rec_pag_actual} / {self._rec_total_pag}"
            if self._rec_total_pag else "—")

    def _rec_pag_ant(self):
        if self._rec_pag_actual > 1:
            self._rec_pag_actual -= 1; self._rec_upd_pag(); self._draw_crop_preview()

    def _rec_pag_sig(self):
        if self._rec_pag_actual < self._rec_total_pag:
            self._rec_pag_actual += 1; self._rec_upd_pag(); self._draw_crop_preview()

    def _rec_ir_pag(self):
        p = self.spin_ir_rec.value()
        if 1 <= p <= self._rec_total_pag:
            self._rec_pag_actual = p; self._rec_upd_pag(); self._draw_crop_preview()

    def _preview_rec_auto(self):
        """Previsualiza la página actual con la línea de corte, sin warning."""
        if not self.archivo_pdf: return
        self._draw_crop_preview()

    def _preview_rec(self):
        if not self.archivo_pdf:
            QMessageBox.warning(self, "Aviso", "Primero abra un archivo PDF."); return
        self._draw_crop_preview()

    def _draw_crop_preview(self):
        """Renderiza la página y dibuja la línea de corte encima."""
        try:
            from PyQt5.QtGui import QPainter, QPen, QColor, QFont
            from PyQt5.QtCore import QRect

            doc  = fitz.open(self.archivo_pdf)
            idx  = max(0, min(doc.page_count-1, self._rec_pag_actual-1))
            pix  = doc.load_page(idx).get_pixmap(matrix=fitz.Matrix(2,2), alpha=False)
            img  = fitz_pixmap_to_pil(pix)
            if self.btn_mejorar.isChecked():
                img = enhance_pil(img, 1.2, 1.3)
            doc.close()

            # Escalar al tamaño del panel
            w_panel = max(self.preview_rec.width()-10, 100)
            h_panel = max(self.preview_rec.height()-10, 100)
            qpix = pil_to_qpixmap(img).scaled(
                w_panel, h_panel, Qt.KeepAspectRatio, Qt.SmoothTransformation)

            # Dibujar línea de corte sobre el pixmap
            painter = QPainter(qpix)
            painter.setRenderHint(QPainter.Antialiasing)

            modo = "vertical" if self.radio_vert.isChecked() else "horizontal"
            self.preview_rec.mode = modo
            iw, ih = qpix.width(), qpix.height()

            # Línea roja semitransparente gruesa
            pen = QPen(QColor(220, 40, 40, 230))
            pen.setWidth(3)
            pen.setStyle(Qt.DashLine)
            painter.setPen(pen)

            if modo == "vertical":
                x = int(iw * self.preview_rec.crop_pct)
                painter.drawLine(x, 0, x, ih)
                # Flechas indicadoras
                painter.setPen(QPen(QColor(220, 40, 40, 200)))
                painter.setBrush(QColor(220, 40, 40, 180))
                # Etiqueta izquierda
                painter.setFont(QFont("Segoe UI", 9, QFont.Bold))
                painter.setPen(QColor(255, 255, 255))
                painter.fillRect(QRect(x-80, ih//2-16, 70, 26), QColor(220, 40, 40, 200))
                painter.drawText(QRect(x-80, ih//2-16, 70, 26), Qt.AlignCenter, "◀ Pág 1")
                painter.fillRect(QRect(x+10, ih//2-16, 70, 26), QColor(220, 40, 40, 200))
                painter.drawText(QRect(x+10, ih//2-16, 70, 26), Qt.AlignCenter, "Pág 2 ▶")
                # Etiqueta superior
                painter.fillRect(QRect(x-52, 10, 104, 28), QColor(220, 40, 40, 220))
                painter.drawText(QRect(x-52, 10, 104, 28), Qt.AlignCenter, "✂ Corte V")
            else:
                y = int(ih * self.preview_rec.crop_pct)
                painter.drawLine(0, y, iw, y)
                painter.setFont(QFont("Segoe UI", 9, QFont.Bold))
                painter.setPen(QColor(255, 255, 255))
                painter.fillRect(QRect(iw//2-52, y-36, 104, 26), QColor(220, 40, 40, 200))
                painter.drawText(QRect(iw//2-52, y-36, 104, 26), Qt.AlignCenter, "▲ Pág 1")
                painter.fillRect(QRect(iw//2-52, y+10, 104, 26), QColor(220, 40, 40, 200))
                painter.drawText(QRect(iw//2-52, y+10, 104, 26), Qt.AlignCenter, "▼ Pág 2")
                painter.fillRect(QRect(iw//2-57, 10, 114, 28), QColor(220, 40, 40, 220))
                painter.setPen(QColor(255, 255, 255))
                painter.drawText(QRect(iw//2-57, 10, 114, 28), Qt.AlignCenter, "✂ Corte H")

            painter.end()
            self.preview_rec.setPixmap(qpix)
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _guardar_rec(self):
        if not self.archivo_pdf:
            QMessageBox.warning(self, "Aviso", "Primero abra un archivo PDF."); return
        modo = "vertical" if self.radio_vert.isChecked() else "horizontal"
        ini  = self.spin_ini.value(); fin = self.spin_fin.value()
        if ini > fin:
            QMessageBox.warning(self, "Aviso", "La página inicio no puede ser mayor que la fin."); return
        suf = "-recorte-vertical.pdf" if modo=="vertical" else "-recorte-horizontal.pdf"
        out, _ = QFileDialog.getSaveFileName(self, "Guardar",
                     os.path.splitext(self.archivo_pdf)[0]+suf, "PDF (*.pdf)")
        if not out: return
        self.progress_rec.setValue(0)
        self.lbl_estado_rec.setText("Procesando recorte, por favor espere...")
        self.crop_worker = CropWorker(self.archivo_pdf, out, modo, ini, fin,
                                      enhance=self.btn_mejorar.isChecked(),
                                      crop_pct=self.preview_rec.crop_pct)
        self.crop_thread = QThread()
        self.crop_worker.moveToThread(self.crop_thread)
        self.crop_worker.progreso.connect(self.progress_rec.setValue)
        self.crop_worker.terminado.connect(self._rec_ok)
        self.crop_worker.error.connect(self._rec_err)
        self.crop_thread.started.connect(self.crop_worker.run)
        self.crop_thread.start()

    def _rec_ok(self, path):
        self.progress_rec.setValue(self.progress_rec.maximum())
        self.lbl_estado_rec.setText(f"Guardado: {os.path.basename(path)}")
        QMessageBox.information(self, "Listo", f"Recorte guardado en:\n{path}")
        if self.crop_thread: self.crop_thread.quit(); self.crop_thread.wait()

    def _rec_err(self, msg):
        self.lbl_estado_rec.setText(f"Error: {msg}")
        QMessageBox.critical(self, "Error", msg)
        if self.crop_thread: self.crop_thread.quit(); self.crop_thread.wait()

    # ── PESTAÑA BRILLO / CONTRASTE ─────────────
    def _build_ajustar(self):
        w = QWidget()
        # Layout horizontal principal: herramientas | vista previa
        main_h = QHBoxLayout(w)
        main_h.setContentsMargins(16, 16, 16, 24)
        main_h.setSpacing(16)

        # ── Panel izquierdo (herramientas) ──
        left_w = QWidget()
        lay = QVBoxLayout(left_w)
        lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(14)
        left_w.setFixedWidth(390)

        g = QGroupBox("Archivo PDF"); gl = QHBoxLayout(g)
        self.lbl_file_aj = QLabel("Ningún archivo seleccionado")
        self.lbl_file_aj.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        btn = QPushButton("Abrir PDF"); btn.setObjectName("btn_sec")
        btn.setFixedWidth(130); btn.clicked.connect(self._sel_aj)
        gl.addWidget(self.lbl_file_aj); gl.addWidget(btn)
        lay.addWidget(g)

        g2 = QGroupBox("Ajustes de imagen"); gl2 = QVBoxLayout(g2); gl2.setSpacing(12)

        # ── Brillo ──
        fb_top = QHBoxLayout()
        lb = QLabel("☀  Brillo"); lb.setFixedWidth(90)
        self.lbl_bval = QLabel("1.00"); self.lbl_bval.setFixedWidth(40)
        self.lbl_bval.setAlignment(Qt.AlignCenter)
        br = QPushButton("Reset"); br.setObjectName("btn_sec")
        br.setFixedWidth(80); br.setFixedHeight(28)
        br.clicked.connect(lambda: self.slider_bright.setValue(100))
        fb_top.addWidget(lb); fb_top.addStretch(); fb_top.addWidget(self.lbl_bval); fb_top.addWidget(br)
        self.slider_bright = QSlider(Qt.Horizontal)
        self.slider_bright.setMinimum(50); self.slider_bright.setMaximum(300)
        self.slider_bright.setValue(100)
        self.slider_bright.valueChanged.connect(lambda v: (
            self.lbl_bval.setText(f"{v/100:.2f}"), self._preview_aj_auto()))
        gl2.addLayout(fb_top)
        gl2.addWidget(self.slider_bright)

        # ── Contraste ──
        fc_top = QHBoxLayout()
        lc = QLabel("◑  Contraste"); lc.setFixedWidth(90)
        self.lbl_cval = QLabel("1.00"); self.lbl_cval.setFixedWidth(40)
        self.lbl_cval.setAlignment(Qt.AlignCenter)
        cr = QPushButton("Reset"); cr.setObjectName("btn_sec")
        cr.setFixedWidth(80); cr.setFixedHeight(28)
        cr.clicked.connect(lambda: self.slider_con.setValue(100))
        fc_top.addWidget(lc); fc_top.addStretch(); fc_top.addWidget(self.lbl_cval); fc_top.addWidget(cr)
        self.slider_con = QSlider(Qt.Horizontal)
        self.slider_con.setMinimum(50); self.slider_con.setMaximum(300)
        self.slider_con.setValue(100)
        self.slider_con.valueChanged.connect(lambda v: (
            self.lbl_cval.setText(f"{v/100:.2f}"), self._preview_aj_auto()))
        gl2.addLayout(fc_top)
        gl2.addWidget(self.slider_con)

        # ── Botón Monocromo ──
        sep = QFrame(); sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet("color: #DDE3EE; background: #DDE3EE; max-height:1px;")
        gl2.addWidget(sep)
        self.btn_mono = QPushButton("⬛  Convertir a Monocromo (negro puro)")
        self.btn_mono.setObjectName("btn_mono")
        self.btn_mono.setCheckable(True)
        self.btn_mono.setToolTip(
            "Activa la visualización en Monocromo (negro puro).\n"
            "Podrá seguir manipulando el brillo/contraste y guardar con 'Guardar PDF ajustado'.")
        self.btn_mono.clicked.connect(self._toggle_mono)
        gl2.addWidget(self.btn_mono)

        self.btn_gray = QPushButton("🔘  Convertir a Escala de Grises")
        self.btn_gray.setObjectName("btn_gray")
        self.btn_gray.setCheckable(True)
        self.btn_gray.setToolTip(
            "Activa la visualización en Escala de Grises.\n"
            "Podrá seguir manipulando el brillo/contraste y guardar con 'Guardar PDF ajustado'.")
        self.btn_gray.clicked.connect(self._toggle_gray)
        gl2.addWidget(self.btn_gray)

        lay.addWidget(g2)

        # Navegación de páginas en el panel izquierdo
        g_nav = QGroupBox("Navegación de páginas"); gl_nav = QVBoxLayout(g_nav)
        fn = QHBoxLayout(); fn.setSpacing(8)
        self.btn_ant = QPushButton("◀"); self.btn_ant.setObjectName("btn_nav")
        self.btn_ant.clicked.connect(self._pag_ant)
        self.lbl_pag = QLabel("—"); self.lbl_pag.setObjectName("lbl_pagina")
        self.lbl_pag.setAlignment(Qt.AlignCenter); self.lbl_pag.setFixedWidth(110)
        self.btn_sig = QPushButton("▶"); self.btn_sig.setObjectName("btn_nav")
        self.btn_sig.clicked.connect(self._pag_sig)
        fn.addWidget(QLabel("Página:")); fn.addWidget(self.btn_ant)
        fn.addWidget(self.lbl_pag); fn.addWidget(self.btn_sig); fn.addStretch()
        gl_nav.addLayout(fn)
        fi = QHBoxLayout(); fi.setSpacing(8)
        self.spin_ir = QSpinBox(); self.spin_ir.setMinimum(1); self.spin_ir.setFixedWidth(70)
        btn_ir = QPushButton("Ir a página"); btn_ir.setObjectName("btn_sec")
        btn_ir.setFixedHeight(32); btn_ir.clicked.connect(self._ir_pag)
        fi.addWidget(self.spin_ir); fi.addWidget(btn_ir); fi.addStretch()
        gl_nav.addLayout(fi)
        lay.addWidget(g_nav)

        fa = QVBoxLayout(); fa.setSpacing(10)
        b1 = QPushButton("Ver previsualización"); b1.setObjectName("btn_sec")
        b1.clicked.connect(self._preview_aj)
        b2 = QPushButton("Guardar PDF ajustado"); b2.clicked.connect(self._guardar_aj)
        fa.addWidget(b1); fa.addWidget(b2)
        lay.addLayout(fa)

        g3 = QGroupBox("Progreso"); gl3 = QVBoxLayout(g3)
        self.progress_aj = QProgressBar(); self.progress_aj.setValue(0)
        self.lbl_estado_aj = QLabel("Listo"); self.lbl_estado_aj.setObjectName("lbl_estado")
        gl3.addWidget(self.progress_aj); gl3.addWidget(self.lbl_estado_aj)
        lay.addWidget(g3)
        lay.addStretch()

        main_h.addWidget(left_w)

        # ── Separador vertical ──
        vline = QFrame(); vline.setFrameShape(QFrame.VLine); vline.setObjectName("sep")
        main_h.addWidget(vline)

        # ── Panel derecho (vista previa grande) ──
        g4 = QGroupBox("Vista previa"); gl4 = QVBoxLayout(g4)

        # Barra de Zoom
        zoom_lay = QHBoxLayout()
        self.lbl_zoom_title = QLabel("🔍 Zoom:")
        self.lbl_zoom_title.setFixedWidth(50)
        self.slider_zoom = QSlider(Qt.Horizontal)
        self.slider_zoom.setMinimum(25)
        self.slider_zoom.setMaximum(400)
        self.slider_zoom.setValue(100)
        self.lbl_zoom_val = QLabel("100%")
        self.lbl_zoom_val.setFixedWidth(45)
        self.lbl_zoom_val.setAlignment(Qt.AlignCenter)
        self.slider_zoom.valueChanged.connect(self._on_zoom_changed)

        zoom_lay.addWidget(self.lbl_zoom_title)
        zoom_lay.addWidget(self.slider_zoom)
        zoom_lay.addWidget(self.lbl_zoom_val)
        gl4.addLayout(zoom_lay)

        self.preview_scroll = PanningScrollArea()
        self.preview_scroll.setAlignment(Qt.AlignCenter)
        self.preview_scroll.setMinimumHeight(600)
        self.preview_scroll.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.preview_scroll.setStyleSheet(
            "border:1.5px dashed #C5CEE8;border-radius:8px;background:#FAFBFD;")

        self.preview_aj = QLabel("Abra un PDF, ajuste los valores y presione 'Ver previsualización'")
        self.preview_aj.setAlignment(Qt.AlignCenter)
        self.preview_aj.setStyleSheet("color:#9CA3AF;background:transparent;")
        self.preview_aj.setAttribute(Qt.WA_TransparentForMouseEvents, True)

        self.preview_scroll.setWidget(self.preview_aj)
        gl4.addWidget(self.preview_scroll)
        main_h.addWidget(g4, stretch=1)

        return w

    def _sel_aj(self):
        f, _ = QFileDialog.getOpenFileName(self, "Abrir PDF", "", "PDF (*.pdf)")
        if f: self.cargar_pdf(f)

    def _upd_pag(self):
        self.lbl_pag.setText(
            f"{self._aj_pag_actual} / {self._aj_total_pag}"
            if self._aj_total_pag else "—")

    def _pag_ant(self):
        if self._aj_pag_actual > 1:
            self._aj_pag_actual -= 1; self._upd_pag(); self._preview_aj()

    def _pag_sig(self):
        if self._aj_pag_actual < self._aj_total_pag:
            self._aj_pag_actual += 1; self._upd_pag(); self._preview_aj()

    def _ir_pag(self):
        p = self.spin_ir.value()
        if 1 <= p <= self._aj_total_pag:
            self._aj_pag_actual = p; self._upd_pag(); self._preview_aj()

    def _toggle_mono(self):
        if self.btn_mono.isChecked():
            self.btn_mono.setText("🟩  Monocromo (negro puro): ON")
            if self.btn_gray.isChecked():
                self.btn_gray.setChecked(False)
                self.btn_gray.setText("🔘  Convertir a Escala de Grises")
        else:
            self.btn_mono.setText("⬛  Convertir a Monocromo (negro puro)")
        self._preview_aj_auto()

    def _toggle_gray(self):
        if self.btn_gray.isChecked():
            self.btn_gray.setText("🟩  Escala de Grises: ON")
            if self.btn_mono.isChecked():
                self.btn_mono.setChecked(False)
                self.btn_mono.setText("⬛  Convertir a Monocromo (negro puro)")
        else:
            self.btn_gray.setText("🔘  Convertir a Escala de Grises")
        self._preview_aj_auto()

    def _on_zoom_changed(self, val):
        self._update_preview_display()

    def _update_preview_display(self):
        if not hasattr(self, 'last_img_aj') or self.last_img_aj is None:
            return
        zoom = self.slider_zoom.value()
        self.lbl_zoom_val.setText(f"{zoom}%")

        w = max(10, int(self.last_img_aj.width * (zoom / 100.0)))
        h = max(10, int(self.last_img_aj.height * (zoom / 100.0)))

        qpix = pil_to_qpixmap(self.last_img_aj).scaled(
            w, h, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.preview_aj.setPixmap(qpix)
        self.preview_aj.setFixedSize(w, h)
        self._upd_pag()

    def _preview_aj_auto(self):
        """Previsualiza silenciosamente (sin warning) al mover sliders o al cargar."""
        if not self.archivo_pdf: return
        try:
            doc  = fitz.open(self.archivo_pdf)
            idx  = max(0, min(doc.page_count-1, self._aj_pag_actual-1))
            pix  = doc.load_page(idx).get_pixmap(matrix=fitz.Matrix(2,2), alpha=False)
            img  = enhance_pil(fitz_pixmap_to_pil(pix),
                                self.slider_bright.value()/100,
                                self.slider_con.value()/100)
            if self.btn_mono.isChecked():
                img = img.convert("L").point(lambda x: 255 if x > 128 else 0, "1").convert("RGB")
            elif self.btn_gray.isChecked():
                img = img.convert("L").convert("RGB")
            doc.close()
            self.last_img_aj = img
            self._update_preview_display()
        except Exception:
            pass

    def _preview_aj(self):
        if not self.archivo_pdf:
            QMessageBox.warning(self, "Aviso", "Primero abra un archivo PDF."); return
        try:
            doc  = fitz.open(self.archivo_pdf)
            idx  = max(0, min(doc.page_count-1, self._aj_pag_actual-1))
            pix  = doc.load_page(idx).get_pixmap(matrix=fitz.Matrix(2,2), alpha=False)
            img  = enhance_pil(fitz_pixmap_to_pil(pix),
                                self.slider_bright.value()/100,
                                self.slider_con.value()/100)
            if self.btn_mono.isChecked():
                img = img.convert("L").point(lambda x: 255 if x > 128 else 0, "1").convert("RGB")
            elif self.btn_gray.isChecked():
                img = img.convert("L").convert("RGB")
            doc.close()
            self.last_img_aj = img
            self._update_preview_display()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def _guardar_aj(self):
        if not self.archivo_pdf:
            QMessageBox.warning(self, "Aviso", "Primero abra un archivo PDF."); return
        out, _ = QFileDialog.getSaveFileName(self, "Guardar",
                     os.path.splitext(self.archivo_pdf)[0]+"-ajustado.pdf", "PDF (*.pdf)")
        if not out: return
        b = self.slider_bright.value() / 100
        c = self.slider_con.value()    / 100
        mono = self.btn_mono.isChecked()
        gray = self.btn_gray.isChecked()
        self.progress_aj.setValue(0)
        if mono:
            self.lbl_estado_aj.setText(f"Aplicando brillo={b:.2f}  contraste={c:.2f} y Monocromo — espere...")
        elif gray:
            self.lbl_estado_aj.setText(f"Aplicando brillo={b:.2f}  contraste={c:.2f} y Escala de Grises — espere...")
        else:
            self.lbl_estado_aj.setText(f"Aplicando brillo={b:.2f}  contraste={c:.2f} — espere...")
        self.adjust_worker = AdjustWorker(self.archivo_pdf, out, b, c, monochrome=mono, grayscale=gray)
        self.adjust_thread = QThread()
        self.adjust_worker.moveToThread(self.adjust_thread)
        self.adjust_worker.progreso.connect(self.progress_aj.setValue)
        self.adjust_worker.terminado.connect(self._aj_ok)
        self.adjust_worker.error.connect(self._aj_err)
        self.adjust_thread.started.connect(self.adjust_worker.run)
        self.adjust_thread.start()

    def _aj_ok(self, path):
        self.progress_aj.setValue(self.progress_aj.maximum())
        self.lbl_estado_aj.setText(f"Guardado: {os.path.basename(path)}")
        QMessageBox.information(self, "Listo", f"PDF ajustado guardado en:\n{path}")
        if self.adjust_thread: self.adjust_thread.quit(); self.adjust_thread.wait()

    def _aj_err(self, msg):
        self.lbl_estado_aj.setText(f"Error: {msg}")
        QMessageBox.critical(self, "Error", msg)
        if self.adjust_thread: self.adjust_thread.quit(); self.adjust_thread.wait()

    def _guardar_mono(self):
        if not self.archivo_pdf:
            QMessageBox.warning(self, "Aviso", "Primero abra un archivo PDF."); return
        out, _ = QFileDialog.getSaveFileName(self, "Guardar monocromo",
                     os.path.splitext(self.archivo_pdf)[0]+"-monocromo.pdf", "PDF (*.pdf)")
        if not out: return
        self.progress_aj.setValue(0)
        self.lbl_estado_aj.setText("Convirtiendo a negro puro — espere...")
        self.lbl_estado_aj.setStyleSheet("color: #1F2937; font-weight: 600;")
        self.btn_mono.setEnabled(False)
        self.mono_worker = MonoWorker(self.archivo_pdf, out)
        self.mono_thread = QThread()
        self.mono_worker.moveToThread(self.mono_thread)
        self.mono_worker.progreso.connect(self.progress_aj.setValue)
        self.mono_worker.terminado.connect(lambda: self._mono_ok(out))
        self.mono_worker.error.connect(self._mono_err)
        self.mono_thread.started.connect(self.mono_worker.run)
        self.mono_thread.start()

    def _mono_ok(self, path):
        self.progress_aj.setValue(100)
        self.lbl_estado_aj.setText(f"✔  Monocromo guardado: {os.path.basename(path)}")
        self.lbl_estado_aj.setStyleSheet("color: #065F46; font-weight: 600;")
        self.btn_mono.setEnabled(True)
        QMessageBox.information(self, "Listo", f"PDF monocromo guardado en:\n{path}")
        if self.mono_thread: self.mono_thread.quit(); self.mono_thread.wait()

    def _mono_err(self, msg):
        self.lbl_estado_aj.setText(f"Error: {msg}")
        self.btn_mono.setEnabled(True)
        QMessageBox.critical(self, "Error", msg)
        if self.mono_thread: self.mono_thread.quit(); self.mono_thread.wait()

    # ── CARGAR PDF (compartido) ─────────────────
    def cargar_pdf(self, archivo):
        self.archivo_pdf = archivo
        nombre = os.path.basename(archivo)

        # Estilo llamativo: fondo verde suave, texto verde oscuro, ícono ✔
        estilo_cargado = (
            "color: #065F46; background: #D1FAE5; border-radius: 7px; "
            "padding: 6px 10px; font-weight: 700; font-size: 10pt; "
            "border: 1.5px solid #6EE7B7;"
        )
        self.lbl_file_rec.setText(f"✔  {nombre}")
        self.lbl_file_rec.setStyleSheet(estilo_cargado)
        self.lbl_file_aj.setText(f"✔  {nombre}")
        self.lbl_file_aj.setStyleSheet(estilo_cargado)

        try:
            doc   = fitz.open(archivo); total = doc.page_count; doc.close()
            self.spin_ini.setMaximum(total)
            self.spin_fin.setMaximum(total); self.spin_fin.setValue(total)
            self.progress_rec.setMaximum(total)
            self.lbl_estado_rec.setText(f"✔  Documento cargado — {total} páginas")
            self.lbl_estado_rec.setStyleSheet("color: #065F46; font-weight: 600;")
            self._rec_total_pag  = total
            self._rec_pag_actual = 1
            self.spin_ir_rec.setMaximum(total); self.spin_ir_rec.setValue(1)
            self._rec_upd_pag()
            self._aj_total_pag  = total
            self._aj_pag_actual = 1
            self.progress_aj.setMaximum(total)
            self.spin_ir.setMaximum(total); self.spin_ir.setValue(1)
            self._upd_pag()
            self.lbl_estado_aj.setText(f"✔  Documento cargado — {total} páginas")
            self.lbl_estado_aj.setStyleSheet("color: #065F46; font-weight: 600;")
            # Auto-previsualizar inmediatamente al cargar
            self._preview_aj_auto()
            self._preview_rec_auto()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ── DRAG & DROP ─────────────────────────────
    def dragEnterEvent(self, e):
        if e.mimeData().hasUrls():
            for u in e.mimeData().urls():
                if u.toLocalFile().lower().endswith(".pdf"):
                    self.overlay.show_over()
                    e.acceptProposedAction()
                    return
        e.ignore()

    def dragLeaveEvent(self, e):
        # ── CLAVE ANTI-PARPADEO ──────────────────────────────────────────
        # dragLeaveEvent se dispara falsamente cuando el cursor pasa sobre
        # widgets hijos. Verificamos si el cursor realmente salió de la
        # ventana comparando su posición global con el rect de la ventana.
        cursor_global = self.mapFromGlobal(self.cursor().pos())
        if self.rect().contains(cursor_global):
            # Cursor sigue dentro → evento falso, ignorar
            e.accept()
            return
        # Cursor realmente salió → ocultar overlay
        self.overlay.hide()
        e.accept()

    def dropEvent(self, e):
        self.overlay.hide()
        for u in e.mimeData().urls():
            p = u.toLocalFile()
            if p.lower().endswith(".pdf"):
                self.cargar_pdf(p)
                break

    def moveEvent(self, e):
        super().moveEvent(e)
        if self.overlay.isVisible():
            self.overlay.sync()

    def resizeEvent(self, e):
        super().resizeEvent(e)
        if self.overlay.isVisible():
            self.overlay.sync()

    def closeEvent(self, e):
        try:
            self.overlay.close()
            if self.crop_thread   and self.crop_thread.isRunning():
                self.crop_thread.quit(); self.crop_thread.wait()
            if self.adjust_thread and self.adjust_thread.isRunning():
                self.adjust_thread.quit(); self.adjust_thread.wait()
        except: pass
        e.accept()

# ══════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════

import hashlib

# ── Contraseña (hash SHA-256 de "admin1234") ──────────────────────────────────
# Para cambiarla: python -c "import hashlib; print(hashlib.sha256(b'nueva').hexdigest())"
PASSWORD_HASH = hashlib.sha256(b"admin1234").hexdigest()

class LoginDialog(QWidget):
    """Ventana de acceso con contraseña."""

    def __init__(self):
        super().__init__()
        self.autenticado = False
        self.intentos    = 0
        self.setWindowTitle("Acceso — PDF Recortar y Ajustar Brillo")
        self.setFixedSize(460, 300)
        self.setWindowFlags(Qt.Window | Qt.WindowTitleHint | Qt.CustomizeWindowHint)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(40, 36, 40, 36)
        lay.setSpacing(18)

        # Ícono / título
        ico = QLabel("🔒")
        ico.setAlignment(Qt.AlignCenter)
        ico.setStyleSheet("font-size: 36pt; background: transparent;")
        lay.addWidget(ico)

        titulo = QLabel("Ingrese la contraseña")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet(
            "font-size: 13pt; font-weight: 700; color: #1E2130; background: transparent;")
        lay.addWidget(titulo)

        # Campo contraseña
        from PyQt5.QtWidgets import QLineEdit
        self.campo = QLineEdit()
        self.campo.setEchoMode(QLineEdit.Password)
        self.campo.setPlaceholderText("Contraseña")
        self.campo.setStyleSheet(
            "border: 1.5px solid #C5CEE8; border-radius: 8px; "
            "padding: 10px 14px; font-size: 11pt; background: #FFFFFF;")
        self.campo.returnPressed.connect(self._verificar)
        lay.addWidget(self.campo)

        # Mensaje de error
        self.lbl_error = QLabel("")
        self.lbl_error.setAlignment(Qt.AlignCenter)
        self.lbl_error.setStyleSheet(
            "color: #DC2626; font-weight: 600; font-size: 9.5pt; background: transparent;")
        lay.addWidget(self.lbl_error)

        # Botón
        btn = QPushButton("  Entrar")
        btn.setStyleSheet(
            "background-color: #4361EE; color: #FFFFFF; border: none; "
            "border-radius: 8px; padding: 11px 0; font-size: 11pt; font-weight: 700;")
        btn.clicked.connect(self._verificar)
        lay.addWidget(btn)

    def _verificar(self):
        from PyQt5.QtWidgets import QLineEdit
        ingresado = hashlib.sha256(self.campo.text().encode()).hexdigest()
        if ingresado == PASSWORD_HASH:
            self.autenticado = True
            self.close()
        else:
            self.intentos += 1
            self.campo.clear()
            restantes = 5 - self.intentos
            if restantes <= 0:
                QMessageBox.critical(self, "Acceso bloqueado",
                    "Demasiados intentos fallidos.\nLa aplicación se cerrará.")
                self.close()
            else:
                self.lbl_error.setText(
                    f"✘  Contraseña incorrecta. Intentos restantes: {restantes}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)

    login = LoginDialog()
    login.show()
    app.exec_()

    if not login.autenticado:
        sys.exit(0)

    # Segunda fase: abrir la app principal
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())
