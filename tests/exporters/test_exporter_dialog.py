import pytest

import pyqtgraph as pg

from tests.ui_testing import mouseClick


app = pg.mkQApp()


def test_export_dialog():
    plt = pg.PlotWidget()
    y1 = [1,3,2,3,1,6,9,8,4,2]
    plt.plot(y=y1)
    plt.show()

    # # export dialog doesn't exist
    assert plt.scene().exportDialog is None      
    mouseClick(
        plt,
        pos=pg.Qt.QtCore.QPointF(plt.mapFromGlobal(plt.geometry().center())),
        button=pg.Qt.QtCore.Qt.MouseButton.RightButton
    )
    plt.scene().contextMenu[0].trigger()  # show dialog
    plt.scene().showExportDialog()
    assert plt.scene().exportDialog.isVisible()
    plt.scene().exportDialog.close()
    app.processEvents()
    plt.close()


@pytest.mark.parametrize("stylesheet", ["", "QWidget { font-size: 18px; }"])
def test_export_dialog_initial_size(qtbot, stylesheet):
    from pyqtgraph.GraphicsScene.exportDialog import ExportDialog

    plt = pg.PlotWidget()
    qtbot.addWidget(plt)
    plt.plot([1, 3, 2])
    plt.show()
    dialog = ExportDialog(plt.scene())
    try:
        dialog.setStyleSheet(stylesheet)
        dialog.show(plt.plotItem)
        app.processEvents()

        available = dialog.screen().availableGeometry().size()
        preferred = dialog.sizeHint().expandedTo(pg.Qt.QtCore.QSize(400, 600))
        assert dialog.size().width() >= min(preferred.width(), available.width())
        assert dialog.size().height() >= min(preferred.height(), available.height())

        if available.width() >= 400 and available.height() >= 600:
            assert dialog.ui.paramTree.height() > dialog.ui.formatList.height()

        # Reopening must not undo a manual resize.
        dialog.resize(350, 450)
        manual_size = dialog.size()
        dialog.close()
        dialog.show(plt.plotItem)
        assert dialog.size() == manual_size
    finally:
        dialog.close()


def test_export_dialog_preserves_explicit_size(qtbot):
    from pyqtgraph.GraphicsScene.exportDialog import ExportDialog

    plt = pg.PlotWidget()
    qtbot.addWidget(plt)
    plt.plot([1, 3, 2])
    plt.show()
    dialog = ExportDialog(plt.scene())
    try:
        dialog.resize(350, 450)
        manual_size = dialog.size()
        dialog.show(plt.plotItem)
        assert dialog.size() == manual_size
    finally:
        dialog.close()
