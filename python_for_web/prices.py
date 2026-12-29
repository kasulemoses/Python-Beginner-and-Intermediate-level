from fastapi import FastAPI, HTTPException

app = FastAPI(title='Shop prices')

PRICES = {'sugar': 5000, 'soap': 3500, 'rice': 5500, 'bread': 6000}


@app.get('/prices')
def list_prices(max_price: int | None = None):
    if max_price is None:
        return PRICES
    return {item: price for item, price in PRICES.items() if price <= max_price}


@app.get('/prices/{item}')
def get_price(item: str):
    if item not in PRICES:
        raise HTTPException(status_code=404, detail='Item not found')
    return {'item': item, 'price': PRICES[item]}
