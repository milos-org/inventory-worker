def sync(stock):
    return {sku: max(count, 0) for sku, count in stock.items()}
