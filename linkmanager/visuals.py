"""Paint small native workbench details; labels remain real Qt model data."""
from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QPainter, QPen
from PySide6.QtWidgets import QApplication, QStyle, QStyleOptionViewItem, QStyledItemDelegate, QWidget

from .theme import theme_color

TONE_ROLE = Qt.ItemDataRole.UserRole + 1


def status_tone(state):
    if state.get("status") in (None, "待检查", "待创建", "目标不存在"):
        return "muted"
    if state.get("correct"):
        return "good"
    if state.get("status") in ("检查失败", "链接源缺失", "源路径不存在", "源类型不符", "未知重解析点"):
        return "error"
    return "warning"


class LinkMark(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(31, 31)
        self.setAccessibleName("链接管理器")

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(theme_color("accent"))
        p.drawRoundedRect(QRectF(0.5, 0.5, 30, 30), 8, 8)
        p.translate(15.5, 15.5)
        p.rotate(-42)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(theme_color("on_accent"), 2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawRoundedRect(QRectF(-10, -3.6, 11, 7.2), 3.4, 3.4)
        p.drawRoundedRect(QRectF(-1, -3.6, 11, 7.2), 3.4, 3.4)


class LedgerDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        native = QApplication.instance().property("linkmanager_high_contrast")
        tone = index.data(TONE_ROLE)
        if not tone or native:
            super().paint(painter, option, index)
        else:
            opt = QStyleOptionViewItem(option)
            self.initStyleOption(opt, index)
            text = opt.text
            opt.text = ""
            style = opt.widget.style() if opt.widget else QApplication.style()
            style.drawControl(QStyle.ControlElement.CE_ItemViewItem, opt, painter, opt.widget)
            painter.save()
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setFont(opt.font)
            width = min(option.rect.width() - 8, opt.fontMetrics.horizontalAdvance(text) + 16)
            if width > 0:
                rect = QRectF(option.rect.left() + 4, option.rect.center().y() - 9.5, width, 20)
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(theme_color(tone + "_wash"))
                painter.drawRoundedRect(rect, 5, 5)
                painter.setPen(theme_color(tone))
                visible = opt.fontMetrics.elidedText(text, Qt.TextElideMode.ElideRight, int(width - 8))
                painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, visible)
            painter.restore()
        if (not native and index.column() == 0 and
                option.state & QStyle.StateFlag.State_Selected):
            painter.fillRect(option.rect.left(), option.rect.top(), 3, option.rect.height(), theme_color("accent"))
