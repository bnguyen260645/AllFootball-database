from models.models import Forum, Comment
from services.services import create_post, get_comments_for_post


EXISTING_USER_ID = 1


def check(label, condition):
    print(("PASS: " if condition else "FAIL: ") + label)


print("\n--- Testing Forum.create() ---")

post = Forum.create(
    user_id=EXISTING_USER_ID,
    title="Test Post",
    content="This is a test post."
)

print("Created post:", post.__dict__)

forum_pk = Forum.primary_key()
forum_id = getattr(post, forum_pk)

check("Forum.create() assigned primary key", forum_id is not None)


print("\n--- Testing Forum.get() ---")

found_post = Forum.get(forum_id)
print("Found post:", found_post.__dict__)

check("Forum.get() returned Forum object", isinstance(found_post, Forum))
check("Forum.get() returned correct post", getattr(found_post, forum_pk) == forum_id)


print("\n--- Testing Forum.save() update ---")

found_post.title = "Updated Test Post"
found_post.save()

updated_post = Forum.get(forum_id)
print("Updated post:", updated_post.__dict__)

check("Forum.save() updated title", updated_post.title == "Updated Test Post")


print("\n--- Testing Forum.query() ---")

post_results = Forum.query(user_id=EXISTING_USER_ID)
print("Forum query results:", [p.__dict__ for p in post_results])

check("Forum.query() returned results", len(post_results) > 0)


print("\n--- Testing Comment.create() ---")

comment = Comment.create(
    forum_id=forum_id,
    user_id=EXISTING_USER_ID,
    content="This is a test comment."
)

print("Created comment:", comment.__dict__)

comment_pk = Comment.primary_key()
comment_id = getattr(comment, comment_pk)

check("Comment.create() assigned primary key", comment_id is not None)


print("\n--- Testing Comment.get() ---")

found_comment = Comment.get(comment_id)
print("Found comment:", found_comment.__dict__)

check("Comment.get() returned Comment object", isinstance(found_comment, Comment))
check("Comment.get() returned correct comment", getattr(found_comment, comment_pk) == comment_id)


print("\n--- Testing Comment.query(forum_id=...) ---")

comment_results = Comment.query(forum_id=forum_id)
print("Comment query results:", [c.__dict__ for c in comment_results])

check("Comment.query() returned results", len(comment_results) > 0)


print("\n--- Testing create_post() with registered user ---")

new_post = create_post(EXISTING_USER_ID, "Service Post", "Created via service.")
check("create_post() returns Forum object for registered user", new_post is not None)

new_post_id = getattr(new_post, forum_pk) if new_post else None


print("\n--- Testing create_post() with unregistered user ---")

bad_post = create_post(999999, "Bad Post", "Should not be created.")
check("create_post() returns None for unregistered user", bad_post is None)


print("\n--- Testing get_comments_for_post() ---")

service_comments = get_comments_for_post(forum_id)
print("Comments for post:", [c.__dict__ for c in service_comments])

check("get_comments_for_post() returned list", isinstance(service_comments, list))
check("get_comments_for_post() found the comment", len(service_comments) > 0)


print("\n--- Testing delete cleanup ---")

Comment.delete(comment_id)
Forum.delete(forum_id)
if new_post_id:
    Forum.delete(new_post_id)

print("Deleted comment id:", comment_id)
print("Deleted post id:", forum_id)

print("\n--- Done testing Forum and Comment ---")
