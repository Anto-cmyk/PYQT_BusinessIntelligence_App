from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class Home(QWidget):
    def __init__(self):
        super().__init__()
        
        #self.layout = QVBoxLayout()
        #title
        self.title = QLabel("Home")
        self.title.setAlignment(Qt.AlignCenter)
        #PRODUCT SECTION
            #name
        self.itm_name_label = QLabel("ITEM NAME:")
        self.itm_name = QLineEdit()
           #quantity
        self.itm_qty_label = QLabel("Quantity:")
        self.itm_qty = QLineEdit()
           #price
        self.itm_price_label = QLabel("Price:")
        self.itm_price = QLineEdit()
        self.itm_price.setText("0.00")
        self.itm_price.setReadOnly(True)
            #Add another item btn
        self.add_another_itm_btn = QPushButton("Add Another")
        self.sell_btn = QPushButton("Compute total")
        
        #Creating two mini_layouts
        self.layout1 = QHBoxLayout()
        self.layout2 = QVBoxLayout()
        
        self.item_name_row = QHBoxLayout()
        self.item_qty_row = QHBoxLayout()
        self.item_price_row = QHBoxLayout()
        self.btn_layout = QHBoxLayout() # For the buttons
        self.main_layout = QVBoxLayout() # The main layout for the QWidget
        
        
        # Add widgets to their respective row layouts:
        self.item_name_row.addWidget(self.itm_name_label)
        self.item_name_row.addWidget(self.itm_name)

        self.item_qty_row.addWidget(self.itm_qty_label)
        self.item_qty_row.addWidget(self.itm_qty)

        self.item_price_row.addWidget(self.itm_price_label)
        self.item_price_row.addWidget(self.itm_price)

                # Add buttons to the button layout:
        self.btn_layout.addWidget(self.add_another_itm_btn)
        self.btn_layout.addWidget(self.sell_btn)

                         # --- Combining the sections ---

                # Layout 1 (Title/Header) - Use self.title's setAlignment instead of adding it with AlignTop later
        self.layout1.addWidget(self.title) 

    # Layout 2 (Main Content Stack):
        self.layout2.addLayout(self.item_name_row)
        self.layout2.addLayout(self.item_qty_row)
        self.layout2.addLayout(self.item_price_row)
        self.layout2.addLayout(self.btn_layout) 
          # Add a spacer or stretch after the button layout to push everything to the top
        self.layout2.addStretch(1) 

                     # --- Main Window Layout ---
        self.main_layout.addLayout(self.layout1)
        self.main_layout.addLayout(self.layout2)
        self.setLayout(self.main_layout)
        
        
        """ self.layout1 = QHBoxLayout()
        self.layout2 = QHBoxLayout()
        self.layout2_a = QVBoxLayout()
        self.layout2_b = QVBoxLayout()
        self.btn_layout = QHBoxLayout()
        
        #Styling
        self.itm_name,self.itm_qty,self.itm_price.setStyleSheet("width:400px;")
        
        self.btn_layout.addWidget(self.add_another_itm_btn)
        self.btn_layout.addWidget(self.sell_btn)
        
        
        #Adding items to the layout
        self.layout1.addWidget(self.title,alignment=Qt.AlignTop)
        self.layout2.addLayout(self.layout2_a)
        self.layout2.addLayout(self.layout2_b)
        self.layout2_a.addWidget(self.itm_name_label)
        self.layout2_a.addWidget(self.itm_name)
        self.layout2_a.addWidget(self.itm_qty_label)
        self.layout2_a.addWidget(self.itm_qty)
        self.layout2_a.addWidget(self.itm_price_label)
        self.layout2_a.addWidget(self.itm_price)
        self.layout2_a.addLayout(self.btn_layout)
        self.layout2_b.addLayout(self.btn_layout)
        self.layout2_b.addWidget(self.title)
        
        
        
        #Main layout
        self.layout.addLayout(self.layout1)
        self.layout.addLayout(self.layout2)
        self.setLayout(self.layout) """
        
        
        
        
        
app = QApplication([])
window = Home()
window.show()
app.exec_()
        
        