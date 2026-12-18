from typing_extensions import TypedDict
from pydantic import BaseModel
from typing import Literal, Annotated
from datetime import datetime
from langgraph.graph import StateGraph, START, END
from operator import add
from uuid import uuid4

class ProjectQuestion(BaseModel):
    id: str
    text: str
    source_pages: list[str]
    origin: Literal["prepared", "generated"]
    

class Response(BaseModel):
    question_id: str
    text: str

class Exchange(TypedDict):
    question: ProjectQuestion
    response: Response
    start_time: datetime
    end_time: datetime
    episode_id: int
    
class PendingQuestion(BaseModel):
    question: ProjectQuestion
    asked_at: datetime

    
class Session(TypedDict, total=False):
    project_name: str
    project_topic: str 
    session_ended: bool
    exchanges: Annotated[list[Exchange], add]
    current_episode_id: int
    pending_question: PendingQuestion | None
    current_chapters: list[str]
    current_lists: list[ProjectQuestion]


def start_session(state: Session) -> dict:

    return {"session_ended": False, "current_episode_id": 1}


def load_page(state: Session, store: store)-> dict:
    # loads project and search for pages then return research results
    results = store.lookup(state.get('project_name'), state.get('project_input'))
    results.get_all()
    # filter through exchanges and remove question_ids that was inside
    return {
        "current_chapters":  results.chapter,
        "current_lists": results.questions
    }
    
def ask_question(state: Session, store) -> dict:
    all_exchanges = state.get('exchanges', [])
    latest_exchanges = all_exchanges[-3:]
    curr_chapters = state.get('current_chapters')
    curr_questions_list = state.get('current_lists')
    episode_id = state.get('current_episode_id', 1)
    
    # llm_invoke with prompt, pass in last 3 exchanges, plus the curr chapters and list
    # ask it to either ask a new question, or do a follow up. This is the part where i'm not sure
    # because if a follow up means response not meeting the requirement of previous question, it might be
    # asking for clarification, so is it still a new question or follow up? 
    new_or_follow_up = llm_invoke()
    if new_or_follow_up == 'new':
        episode_id += 1
    
    # llm_invoke again with prompt, asking it to choose from a list or generate a new question
    choose_or_generate = llm_invoke()
    if choose:
        questions_asked = {item.question.id for item in all_exchanges}
        filtered_list = [item for item in curr_questions_list if item.question_id not in questions_asked]
        question = llm_invoke() choose from list
        
    if generate:
        question = llm_invoke() generate 
        
    start_time = datetime.now()
        
    return {
        'current_episode_id': 'episode_id',
        'pending_question' : PendingQuestion(question=question, time=start_time),
        'current_list': current_question_list
    }
    
    
class ResponsePayload(BaseModel):
    question_response: str
    switch_topic: str | None
    terminate_session: bool = False
    
    
def human_response(state: Session):
    question = state.get('pending_question')
    response_payload = hitl_interrupt('response')
    question_response = response_payload.question_response
    switch_topic = response_payload.switch_topic
    terminate_session = response_payload.bool
    end_time = datetime.now()
    
    user_response = Response(question_id= question_id, text=res)
                user_exchange = Exchange(
                    # fill in for me
                )
    
    res = {userExchange=user_reponse, session_ended=terminate_session}
    if switch_topic:
        res = {**res, }
                
    return {userExchange, session_ended=terminate_session}

def switch_topic_or_end_session():
    # A UX button on screen that can be pressed at anytime. 
    # on press will allow user to switch to the new topic or end session gracefully. 
    # Not sure how to put on the node. 
    
        
    
        
        
        
        


