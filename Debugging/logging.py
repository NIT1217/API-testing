import logging
from fastapi import FastAPI

app=FastAPI()


# debug configuration gives more info

logging.basicConfig(
    level=logging.info,
    formate="[%(asctime)s](line %(lineno)d)-%(levelname)s-%(message)s"
)

#verify that the   endpoint is created
@app.get('/debug')
def debug_route():
    logging.info('debug inpoint hit')
    # or we can do the print statement , but loginf is more informative
    return {'message':'check_log'}

