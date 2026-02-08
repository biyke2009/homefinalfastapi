import uvicorn
from fastapi import FastAPI
from house_site.api import predict

house_site=FastAPI()
house_site.include_router(predict.predict_router)

if __name__ =='__main__':
    uvicorn.run(house_site, host='127.0.0.1', port=8000)