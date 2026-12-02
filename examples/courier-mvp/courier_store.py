import sqlite3
from calendar import monthrange
from datetime import date
from threading import Lock

FIELDS = ('income', 'expenses', 'meters')
TOTALS = (*FIELDS, 'profit')


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.lock = Lock()
        with self.db:
            self.db.execute(
                'CREATE TABLE IF NOT EXISTS days ('
                'date TEXT PRIMARY KEY, income INTEGER NOT NULL, '
                'expenses INTEGER NOT NULL, meters INTEGER NOT NULL)'
            )

    def save(self, key, values):
        with self.lock, self.db:
            self.db.execute(
                'INSERT INTO days (date,income,expenses,meters) VALUES (?,?,?,?) '
                'ON CONFLICT(date) DO UPDATE SET income=excluded.income, '
                'expenses=excluded.expenses, meters=excluded.meters',
                (key, *values),
            )

    def _totals(self, first, last):
        income = expenses = meters = 0
        for i, e, m in self.db.execute(
            'SELECT income,expenses,meters FROM days WHERE date BETWEEN ? AND ?',
            (first.isoformat(), last.isoformat()),
        ):
            income += i
            expenses += e
            meters += m
        return dict(zip(TOTALS, (income, expenses, meters, income - expenses)))

    def summary(self, day):
        monday = day.toordinal() - day.weekday()
        sunday = min(monday + 6, date.max.toordinal())
        month_end = monthrange(day.year, day.month)[1]
        with self.lock:
            return {
                'day': self._totals(day, day),
                'week': self._totals(date.fromordinal(monday), date.fromordinal(sunday)),
                'month': self._totals(day.replace(day=1), day.replace(day=month_end)),
            }

    def export(self):
        with self.lock:
            return [(key, i, e, m, i - e) for key, i, e, m in self.db.execute(
                'SELECT date,income,expenses,meters FROM days ORDER BY date'
            )]
