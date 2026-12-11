import heapq

class Twitter:

    def __init__(self):
        self.following = {}
        self.tweets = {}
        self.postOrder = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = []
        # heapq.heappush(self.tweets[userId], (postOrder, tweetId))
        if userId not in self.following:
            self.following[userId] = set([userId])
        self.tweets[userId].append((self.postOrder, tweetId))
        self.postOrder -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.following:
            return []

        tweets = []
        for user in self.following[userId]:
            if user in self.tweets:
                tweets.extend(self.tweets[user])
        
        heapq.heapify(tweets)

        feed = []
        feed_length = 10 if len(tweets) >= 10 else len(tweets)
        for i in range(feed_length):
            post = heapq.heappop(tweets)[1]
            feed.append(post)
        return feed


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following or followeeId not in self.following[followerId]:
            return
        self.following[followerId].remove(followeeId)