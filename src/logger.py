import logging 

logging.basicConfig(
    filename='app.log', # Log file name kol chay will be log here 
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
    
    
)

def log_message(message):
    logging.info(message)


def log_error(error_message):
    logging.error(error_message)