"""Colours and styles used across FILO."""

STYLE = """
QMainWindow, #page {
    background: #f6f5ff;
}
#pageTitle {
    color: #14123f;
    font-size: 30px;
    font-weight: bold;
}
#sidebar {
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                stop:0 #26247a, stop:1 #191750);
}
#sidebar QPushButton {
    color: #e8e6ff;
    background: transparent;
    border: none;
    border-radius: 12px;
    padding: 0 18px;
    min-height: 52px;
    text-align: left;
    font-size: 15px;
}
#sidebar QPushButton:hover {
    background: rgba(255, 255, 255, 25);
}
#sidebar QPushButton:checked {
    color: white;
    font-weight: bold;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                stop:0 #7440ff, stop:1 #5326e8);
}
#divider {
    background: rgba(255, 255, 255, 60);
}
#cardTitle {
    color: white;
    font-size: 20px;
    font-weight: bold;
}
#cardCaption {
    color: white;
    font-size: 15px;
}
#actionTile {
    background: rgba(255, 255, 255, 225);
    border: none;
    border-radius: 18px;
    text-align: left;
}
#actionTile:hover {
    background: white;
}
#actionText {
    color: #14123f;
    font-size: 13px;
    font-weight: 600;
    background: transparent;
}
#storageTitle {
    color: #14123f;
    font-size: 19px;
    font-weight: bold;
}
#legendValue {
    color: #14123f;
    font-size: 14px;
    background: transparent;
}
"""