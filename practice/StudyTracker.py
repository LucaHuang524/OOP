#What the program should do
# The tracker records study sessions. Every session has a date, a subject, a duration in minutes, and can describe itself.
# There are three kinds of session, and each earns focus points in its own way:
#Coding: 1 point per minute, plus 20 bonus points if you mark it as finished-without-help
#Reading: 1 point for every 2 minutes
#Past paper: points equal to the score you got (0-100), regardless of duration
#A plain "session" that is none of the three must not be creatable.
#Durations must be positive whole numbers. Dates must look like 2026-12-17. Scores must be 0-100. Anything else is refused with a clear error, and nothing is recorded.
#A session can also be created from a line of text such as "2026-12-17,coding,Python,45,yes" or "2026-12-18,paper,OIA,60,72".
#The tracker can:
#add a session
#find all sessions for a given subject and give them back
#show totals: minutes and points per subject, and overall
#name the most productive day (most points)
#compute your current streak: consecutive days, ending with the most recent one, that have at least one session
#save every session to a text file, and load them back from that file, skipping and reporting bad lines rather than crashing

from abc import ABC, abstractmethod
import re

class SubjectParents(ABC):

    def __init__(self,name,date,subject,duration):
        self.date = date
        self.duration = duration
        self.subject = subject
        self.name = name



    @staticmethod
    def checkdate(data):
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}",data):
            return True
        else:
            return False


    @property
    def date(self):
        return self._date

    @date.setter
    def date(self,date):
        if SubjectParents.checkdate(date):
            self._date = date
            return self._date
        else:
            raise ValueError("Your Date Does Not Seem to match the format")

    @property
    def duration(self):
        return self._duration

    @duration.setter
    def duration(self, duration):
        if isinstance(duration,int) and duration > 0:
            self._duration = duration
            return self._duration
        else:
            raise ValueError("Your Duration Exceeds the time in minutes")


    def describe(self):
        return f"{self.date}, {self.subject} for {self.duration} minutes"

    @abstractmethod
    def points(self):
        pass

class Coding(SubjectParents):
    def __init__(self,name,date, subject, duration,help):
        super().__init__(name,date,subject,duration)
        self.help = help
        self.point = 0

    def points(self):
        if str(self.help).lower() == "yes":
            self.point = int(self.duration) + 20
        else:
            self.point = int(self.duration)
        return self.point


class Reading(SubjectParents):
    def __init__(self,name,date, subject, duration,help):
        super().__init__(name,date, subject, duration)
        self.help = help
        self.point = 0

    def points(self):
        if str(self.help).lower() == "yes":
            self.point = int(self.duration) / 2
        else:
            self.point = int(self.duration)
        return self.point

class Pastpaper(SubjectParents):
    def __init__(self,name,date, subject, duration,score):
        super().__init__(name,date, subject, duration)
        self.help = help
        self.point = 0
        self.score = score

    def points(self):
        pass

    @staticmethod
    def checkscore(score):
        if 100 >=  score >= 0:
            return True
        else:
            return False

    @property
    def scores(self):
        return self._scores

    @scores.setter
    def scores(self,score):
        if isinstance(score, int) and 100 >= score >= 0:
            self._scores = score
            return self._scores
        else:
            return False


class Tracker():
    subjects = ["coding" , "reading" , "pastpaper"]


    def __init__(self,name):
        self.name = name
        self.sessions = {}


    def add(self,clas):
        if isinstance(clas , SubjectParents):
            self.sessions.setdefault(clas, [])
            self.sessions[clas].append([clas.name,clas.duration,clas.date])
        else:
            return False


    def allsession(self,subject):
        if isinstance(subject,SubjectParents):
            for i in self.sessions:



