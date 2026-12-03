#add comment

class Member:
    def __init__(self, member_id, name):
        self._member_id = member_id
        self._name = name

    @property
    def member_id(self):
        return self._member_id

    @property
    def name(self):
        return self._name

class Meeting:
    def __init__(self, meeting_id, book_title):
        self._meeting_id = meeting_id
        self._book_title = book_title
        self._attended = []

    @property
    def meeting_id(self):
        return self._meeting_id

    @property
    def book_title(self):
        return self._book_title

    @property
    def attended(self):
        return list(self._attended)

    def add_attendee(self, member):
        self._attended.append(member)

    def has_attended(self, member):
        return member in self._attended

class BookClub:
    def __init__(self):
        self._members = {}
        self._meetings = {}

    def register_member(self, member_id, name):
        if member_id in self._members:
            raise ValueError("member ID already exists")
        self._members[member_id] = Member(member_id, name)

    def add_meeting(self, meeting_id, book_title):
        if meeting_id in self._meetings:
            raise ValueError("meeting ID alrady exists")
        self._meetings[meeting_id] = Meeting(meeting_id, book_title)

    def mark_attending(self, meeting_id, member_id):
        if meeting_id not in self._meetings:
            raise ValueError("meeting not found")
        if member_id not in self._members:
            raise ValueError("member is not registered")
        meeting = self._meetings[meeting_id]
        member = self._members[member_id]
        if meeting.has_attended(member):
            raise ValueError("member already attended this meeting")
        meeting.add_attendee(member)

    def list_attendees(self, meeting_id):
        if meeting_id not in self._meetings:
            raise ValueError("meeting not found")
        return self._meetings[meeting_id].attended

    def count_attended(self, member_id):
        if member_id not in self._members:
            raise ValueError("member is not registered")
        member = self._members[member_id]
        return sum(1 for m in self._meetings.values() if m.has_attended(member))