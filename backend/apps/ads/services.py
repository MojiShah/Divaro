from functools import partial
from django.db import transaction

def delete_file_after_commit(field_file):
    if not field_file or not field_file.name:
        return
    
    storage = field_file.storage
    file_name = field_file.name
    
    transaction.on_commit(
        partial(storage.delete,file_name),
        robust=True
    )