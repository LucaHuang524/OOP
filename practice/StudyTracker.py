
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
    def __init__(self,name,date, subject, duration):
        super().__init__(name,date, subject, duration)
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
        self.point = 0
        self.score = score

    def points(self):
        return self.score

    @staticmethod
    def checkscore(score):
        if 100 >=  score >= 0:
            return True
        else:
            return False

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self,score):
        if isinstance(score, int) and 100 >= score >= 0:
            self._score = score
            return self._score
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
        if subject in self.subjects:
            for session in self.sessions:
                if type(session).__name__ == subject:
                    print(f"{session[0]},{session[1]},{session[2]}min")
                else:
                    return False
            else:
                return False

    def total_per_subject(self,subject):
        minutes = 0
        points = 0
        if subject in self.subjects:
            for session in self.sessions:
                if type(session).__name__ == subject:
                    minutes += int(session[1])
            for session in self.sessions:
                if type(session).__name__ == subject:
                    points += session.points()
            return points , minutes
        else:
            return 0,0


    def total(self):
        total_points = 0
        total_minutes = 0
        for subject in self.subjects:
            points , minutes = self.total_per_subject(subject)
            total_points += int(points)
            total_minutes += minutes
        return  total_points , total_minutes










