class Twitter:

    def __init__(self):
        self.timestamp = 0
        self.tweets = defaultdict(list)
        self.followerIds = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        self.tweets[userId].append((self.timestamp, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        uid = {userId}
        for followee_id in self.followerIds[userId]:
            uid.add(followee_id)

        heap = []
        heapq.heapify(heap)
        for personId in uid:
            userTweets = self.tweets[personId]
            if userTweets:
                idx = len(userTweets) - 1
                twit = userTweets[idx]
                ts = twit[0]
                tid = twit[1]
                heapq.heappush(heap, (-ts, tid, personId, idx))
        out = []
        while heap and len(out) < 10:
            tmp = heapq.heappop(heap)
            out.append(tmp[1])
            if tmp[3] > 0:
                prev_idx = tmp[3] - 1
                prev_ts, prev_tid = self.tweets[tmp[2]][prev_idx]
                heapq.heappush(heap, (-prev_ts, prev_tid, tmp[2], prev_idx))


        return out
    

    def follow(self, followerId: int, followeeId: int) -> None:

        self.followerIds[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        if followerId in self.followerIds:
            remove = self.followerIds[followerId]
            remove.discard(followeeId)


