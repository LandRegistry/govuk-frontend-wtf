from datetime import date

from werkzeug.datastructures import MultiDict
from wtforms import DateField, Form

from govuk_frontend_wtf.wtforms_widgets import GovDateInput


class DateForm(Form):
    start = DateField(widget=GovDateInput(), format="%d %m %Y")


def values(form):
    field = form.start
    params = field.widget.map_gov_params(field, id=field.id)
    return [item["value"] for item in params["items"]]


def test_initial_date_omits_leading_zeros():
    assert values(DateForm(start=date(2007, 3, 2))) == ["2", "3", "2007"]


def test_submitted_date_keeps_raw_values():
    parts = ["02", "03", "2007"]
    form = DateForm(MultiDict({"start": parts}))
    assert values(form) == parts
