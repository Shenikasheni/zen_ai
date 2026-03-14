import uuid
import logging
from typing import Optional,List,Dict,Any,TypeVar,Generic
from sqlmodel import Session,select,col
from psycopg2 import IntegrityError
from http.client import HTTPException

T=TypeVar("T")

class GenericDal(Generic[T]):
    def __init__(self,model,db:Session):
        self.model=model
        self.db_session=db
        
    def add(self,data:Dict[str,Any])->T:
        """Add Records"""
        try:
            data=self.model(**data)
            self.db_session.add(data)
            self.db_session.commit()
            self.db_session.refresh(data)
            return data
        except IntegrityError as e:
            raise HTTPException("Data already exists")
        except Exception as e:
            logging.error(str(e))
            raise HTTPException("Somethting went  wrong while adding ")
        
    def get_by_id(self,id:uuid.UUID)->Optional[T]:
        """Get record by id"""
        query=select(self.model).filter(col(self.model.id)==id)
        return self.db_session.exec(query).one_or_none() 
    
    def update (self,id:uuid.UUID,data:Dict[str,Any])->T:
        """"Update Records"""
        try:
            existing_data=self.get_by_id(id)
            if existing_data:
                for key, value in data.items():
                    if hasattr(existing_data,key):
                        setattr(existing_data,key,value)
                self.db_session.add(existing_data)
                self.db_session.commit()
                self.db_session.refresh(existing_data)
                return existing_data
            raise HTTPException("Record does not exist")
        except IntegrityError as e :
            raise HTTPException("Data already exists")
        except Exception as e :
            raise HTTPException("Something went wrong while updating")
        
    def delete(self,id:uuid.UUID)->bool:
        """Delete Record Permenently"""
        
        data=self.get_by_id(id)
        if data:
            self.db_session.delete(data)
            self.db_session.commit()
            return True
        raise HTTPException("Record does not exists.")