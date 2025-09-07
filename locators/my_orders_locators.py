class MyOrdersLocators:
    ORDER_HEADER = 'h1[class="entry-title"]'
    PLACED_ORDER = 'a[href^="https://fakestore.testelka.pl/moje-konto/zobacz-zamowienie/"]'
    BUTTON_VIEW_ORDER = 'a[href^="https://fakestore.testelka.pl/moje-konto/zobacz-zamowienie/"]'
    ORDER_NUMBER = 'mark.order-number'
    ORDERED_ITEM = '//table[@class="woocommerce-orders-table woocommerce-MyAccount-orders shop_table shop_table_responsive my_account_orders account-orders-table"]/tbody/tr'