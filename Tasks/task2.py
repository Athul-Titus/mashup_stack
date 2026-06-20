Python_basics = 450
data_sci = 600
tot_price = Python_basics + data_sci
receipt ='''\t\t Receipt
          Python Basics - {0}
          Data Science intro - {1}
          \t\t\tTotal={2}
          \tThankyou \n \t\tVisit Again'''
print(receipt.format(Python_basics,data_sci,tot_price))
print(receipt.upper())
