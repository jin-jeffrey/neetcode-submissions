import heapq
from typing import List

class Twitter:
    def __init__(self):
        self.following = {}
        self.tweets = {}
        self.postOrder = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.following.setdefault(userId, set()).add(userId)
        self.tweets.setdefault(userId, []).append(
            (self.postOrder, tweetId)
        )
        self.postOrder -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        followees = self.following.get(userId, set())
        heap = []

        # Start with the newest tweet from each followee.
        for author in followees:
            posts = self.tweets.get(author)
            if posts:
                index = len(posts) - 1
                order, tweetId = posts[index]
                heap.append((order, tweetId, author, index))

        heapq.heapify(heap)

        feed = []
        while heap and len(feed) < 10:
            order, tweetId, author, index = heapq.heappop(heap)
            feed.append(tweetId)

            # Add this author's next-newest tweet.
            index -= 1
            if index >= 0:
                order, tweetId = self.tweets[author][index]
                heapq.heappush(heap, (order, tweetId, author, index))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        self.following.get(followerId, set()).discard(followeeId)