import sys
import psycopg
from psycopg.rows import dict_row
from datetime import datetime, timezone
    
def getUid(cursor, uinname):
  cursor.execute("SELECT id FROM users WHERE username = %s", (uinname,))
  for row in cursor.fetchall():
    return row["id"]

def getNumFollowers(cursor, uid):
  return cursor.execute("SELECT COUNT(*) AS numfollowers FROM follows WHERE following_id = %s", (uid,)).fetchone()["numfollowers"]

def getPosts(cursor, uid):
  curTime = datetime.now(timezone.utc)
  cursor.execute("SELECT posted_by_id, timestamp, id, post FROM posts WHERE posted_by_id = %s AND (%s - timestamp) < INTERVAL '30' DAY ORDER BY timestamp DESC", (uid, curTime,))
  posts = []
  for row in cursor.fetchall():
    posts.append(row)
  return posts

def getComments(cursor, posts):
  for i in range(len(posts)):
    cursor.execute("SELECT commented_by_id, comment, timestamp FROM comments WHERE under_post_id = %s ORDER BY timestamp DESC", (posts[i]["id"],))
    comments = []
    for row in cursor.fetchall():
      comments.append(row)
    posts[i]["comments"] = comments
  return posts

def getNumComments(post):
  return len(post["comments"])

def getUsername(cursor, uid):
  return cursor.execute("SELECT username from users WHERE id = %s", (uid,)).fetchone()["username"]

def formatPosts(cursor, posts):
  formattedPosts = []
  if (len(posts) < 1):
    formattedPosts.append("\nThis user has no posts.")
  else:
    formattedPosts = []
    posterUsername = getUsername(cursor, posts[0]["posted_by_id"])
    for post in posts:
      formattedPost = "\n" + posterUsername + "\n" + post["timestamp"].strftime("%a %b %d, %Y %I:%M%p") + "\n\n" + post["post"] + "\n-"
      for comment in post["comments"]:
        commentUsername = getUsername(cursor, comment["commented_by_id"])
        formattedPost += "\n\t" + commentUsername + "\n\t" + comment["timestamp"].strftime("%a %b %d, %Y %I:%M%p") + "\n\n\t" + comment["comment"] + "\n"
      formattedPost += "-"
      formattedPosts.append(formattedPost)
  return formattedPosts

def printMetrics(numFollowers, formattedPosts):
  s = 's'
  if (numFollowers == 1):
    s = ''
  headerText = "This user has " + str(numFollowers) + " follower" + s + ".\n\nTheir top 10 most commented-on posts from the last 30 days are:"
  print(headerText)
  for formattedPost in formattedPosts:
    print(formattedPost)

def main():
  if (len(sys.argv) < 2):
    print("This file requires an additional argument to run. Please add a username after the file in this format: [file] [username]")
  else:
    dbPassword = open("postgres_password_donotgit.txt", 'r').readline()
    uinname = sys.argv[1]
    with psycopg.connect(dbname='lab3', user='postgres', password=dbPassword, host='localhost') as connection:
      with connection.cursor(row_factory=dict_row) as cursor:
        uid = getUid(cursor, uinname)
        if (uid is None):
          print("User not found.")
        else:
          numFollowers = getNumFollowers(cursor, uid)
          posts = getPosts(cursor, uid)
          posts = getComments(cursor, posts)
          posts.sort(reverse=True, key=getNumComments)
          formattedPosts = formatPosts(cursor, posts[:10])
          printMetrics(numFollowers, formattedPosts)

main()