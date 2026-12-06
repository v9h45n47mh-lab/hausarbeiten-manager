"""Past unfinished dates stay visible beside the seven-day preview."""
from datetime import date, timedelta
import json
import unittest
from test_engine import e, PARENT, PAUL, MAX, raw, TODAY

class OverdueTests(unittest.TestCase):
    def data(self, **changes):
        return e.save_task(e.empty_data(),raw(**changes),PARENT)

    def test_once_remains_after_due_even_beyond_year_and_persists_reload(self):
        data=self.data(start='2024-01-02',assignees=['Paul'])
        rows=e.agenda_occurrences(json.loads(json.dumps(data)),['Paul'],TODAY)
        self.assertEqual([(r['date'],r['person']) for r in rows],[('2024-01-02','Paul')])

    def test_completed_past_does_not_return_and_future_preview_is_unchanged(self):
        data=self.data(kind='daily',start='2026-11-07',assignees=['Paul'])
        ident=data['tasks'][0]['id']
        data=e.complete(data,ident,'Paul','2026-11-07',PAUL,TODAY)
        data=e.complete(data,ident,'Paul','2026-11-12',PAUL,TODAY)
        rows=e.agenda_occurrences(data,['Paul'],TODAY)
        self.assertEqual([r['date'] for r in rows],['2026-11-08']+[(TODAY+timedelta(days=i)).isoformat() for i in range(7)])
        self.assertTrue(next(r for r in rows if r['date']=='2026-11-12')['completed'])
        self.assertNotIn('2026-11-16',[r['date'] for r in rows])

    def test_overdue_complete_live_result_and_reopen_ownership(self):
        data=self.data(start='2026-11-01',assignees=['Paul'])
        ident=data['tasks'][0]['id']
        done=e.complete(data,ident,'Paul','2026-11-01',PAUL,TODAY)
        self.assertEqual(e.agenda_occurrences(done,['Paul'],TODAY),[])
        restored=e.reopen(done,ident,'Paul','2026-11-01',PAUL,TODAY)
        self.assertEqual(len(e.agenda_occurrences(restored,['Paul'],TODAY)),1)
        for actor in [MAX,PARENT]:
            with self.assertRaises(PermissionError):e.complete(data,ident,'Paul','2026-11-01',actor,TODAY)

    def test_alternation_keeps_overdue_owner_and_next_weeks_owner(self):
        data=self.data(start='2026-11-02',kind='weekly',weekdays=[0],alternating=True,first_person='Paul')
        rows=e.agenda_occurrences(data,['Paul','Maximilian'],TODAY)
        self.assertEqual([(r['date'],r['person']) for r in rows],[('2026-11-02','Paul'),('2026-11-09','Maximilian')])
        self.assertEqual([r['date'] for r in e.agenda_occurrences(data,['Paul'],TODAY)],['2026-11-02'])

    def test_vacation_days_do_not_become_backlog_but_older_work_remains(self):
        data=self.data(start='2026-11-06',kind='daily',assignees=['Paul'])
        data['vacations']=[{'start':'2026-11-07','end':'2026-11-08'}]
        rows=e.agenda_occurrences(data,['Paul'],TODAY)
        self.assertEqual([r['date'] for r in rows if r['date']<TODAY.isoformat()],['2026-11-06'])

    def test_ended_recurrence_retains_only_unfinished_dates(self):
        data=self.data(start='2026-11-01',end='2026-11-03',kind='daily',assignees=['Paul'])
        data=e.complete(data,data['tasks'][0]['id'],'Paul','2026-11-02',PAUL,TODAY)
        self.assertEqual([r['date'] for r in e.agenda_occurrences(data,['Paul'],TODAY)],['2026-11-01','2026-11-03'])
