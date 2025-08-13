from db import get_db
from db.models import Comment


def create_comment_db(user_id, post_id, text):
    db = next(get_db())
    new_comment = Comment(user_id=user_id, post_id=post_id,text=text)
    db.add(new_comment)
    db.commit()
    return True

def get_exact_comment_user_db(user_id):
    db = next(get_db())
    exact_comment = db.query(Comment).filter_by(user_id=user_id).first()
    return exact_comment
def get_exact_comment_post_db(post_id):
    db = next(get_db())
    all_comments = db.query(Comment).filter_by(post_id=post_id).first()
    return all_comments
def update_comment_db(comment_id, change_info, new_info):
    db = next(get_db())
    exact_comment = db.query(Comment).filter_by(id=comment_id).first()
    if exact_comment:
        if change_info == "text":
            exact_comment.text = new_info
        db.commit()
        return True
    return False
def delete_comment_db(comment_id):
    db = next(get_db())
    to_delete_comment = db.query(Comment).filter_by(id=comment_id).first()
    if to_delete_comment:
        db.delete(to_delete_comment)
        db.commit()
        return True
    return False

