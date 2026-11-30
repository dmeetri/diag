import os
import sys
from collections import deque

import psutil
import pyqtgraph as pg
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget

# Сколько секунд истории держим на графике
WINDOW = 60

# "/" на Linux/macOS, "C:\\" на Windows — корень, на котором стоит ОС
DISK_ROOT = os.path.abspath(os.sep)


class MetricPlot(pg.PlotWidget):
    """Один график с rolling-окном и подписью текущего значения в заголовке."""

    def __init__(self, title: str, color: str, parent=None):
        super().__init__(parent=parent)
        self.base_title = title
        self.setTitle(title)
        self.setYRange(0, 100)
        self.setLabel("left", "%")
        self.showGrid(x=True, y=True, alpha=0.3)
        self.setMouseEnabled(x=False, y=False)
        self.hideButtons()

        # Стартуем с нулями, чтобы график сразу занимал всю ширину
        self.data = deque([0.0] * WINDOW, maxlen=WINDOW)
        self.curve = self.plot(pen=pg.mkPen(color, width=2))
        self.curve.setData(list(self.data))

    def push(self, value: float) -> None:
        self.data.append(value)
        self.curve.setData(list(self.data))
        self.setTitle(f"{self.base_title}: {value:.1f}%")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("System Monitor")
        self.resize(900, 750)

        # Светлая тема, сглаженные линии
        pg.setConfigOptions(antialias=True)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.cpu_plot = MetricPlot("CPU", "#e74c3c")
        self.ram_plot = MetricPlot("RAM", "#3498db")
        self.disk_plot = MetricPlot(f"Диск {DISK_ROOT}", "#2ecc71")
        for w in (self.cpu_plot, self.ram_plot, self.disk_plot):
            layout.addWidget(w)

        # Первый вызов cpu_percent(None) всегда возвращает 0.0 — «прогреваем»
        psutil.cpu_percent(interval=None)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_metrics)
        self.timer.start(1000)  # раз в секунду

    def update_metrics(self) -> None:
        # interval=None => «загрузка с момента прошлого вызова», не блокирует
        self.cpu_plot.push(psutil.cpu_percent(interval=None))
        self.ram_plot.push(psutil.virtual_memory().percent)
        self.disk_plot.push(psutil.disk_usage(DISK_ROOT).percent)


def main() -> None:
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()