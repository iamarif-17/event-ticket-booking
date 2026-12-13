# Test report

## Backend (pytest)
```
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0 -- /usr/bin/python3
rootdir: backend
configfile: pyproject.toml
testpaths: tests
plugins: platformdirs-4.13.0, anyio-4.16.0, cov-7.1.0
collecting ... collected 87 items

tests/integration/test_booking.py::test_booking_stores_a_record_and_takes_seats PASSED [  1%]
tests/integration/test_booking.py::test_invalid_ticket_count_is_rejected[0] PASSED [  2%]
tests/integration/test_booking.py::test_invalid_ticket_count_is_rejected[-1] PASSED [  3%]
tests/integration/test_booking.py::test_invalid_ticket_count_is_rejected[1.5] PASSED [  4%]
tests/integration/test_booking.py::test_invalid_ticket_count_is_rejected[2] PASSED [  5%]
tests/integration/test_booking.py::test_invalid_ticket_count_is_rejected[True] PASSED [  6%]
tests/integration/test_booking.py::test_invalid_ticket_count_is_rejected[None] PASSED [  8%]
tests/integration/test_booking.py::test_overbooking_returns_409 PASSED   [  9%]
tests/integration/test_booking.py::test_two_buyers_cannot_take_the_last_seat PASSED [ 10%]
tests/integration/test_booking.py::test_event_with_bookings_cannot_be_deleted PASSED [ 11%]
tests/integration/test_booking.py::test_users_see_only_their_own_bookings PASSED [ 12%]
tests/integration/test_cancellation.py::test_owner_cancels_and_seats_return PASSED [ 13%]
tests/integration/test_cancellation.py::test_only_the_owner_can_cancel PASSED [ 14%]
tests/integration/test_cancellation.py::test_unknown_booking_is_404 PASSED [ 16%]
tests/integration/test_cancellation.py::test_cannot_cancel_twice PASSED  [ 17%]
tests/integration/test_cancellation.py::test_cannot_cancel_after_the_event_starts PASSED [ 18%]
tests/integration/test_cancellation.py::test_simultaneous_cancels_return_seats_once PASSED [ 19%]
tests/integration/test_cancellation.py::test_bookings_say_whether_they_can_be_cancelled PASSED [ 20%]
tests/integration/test_current_user.py::test_valid_token_identifies_the_user PASSED [ 21%]
tests/integration/test_current_user.py::test_bad_token_is_rejected[missing] PASSED [ 22%]
tests/integration/test_current_user.py::test_bad_token_is_rejected[malformed] PASSED [ 24%]
tests/integration/test_current_user.py::test_bad_token_is_rejected[expired] PASSED [ 25%]
tests/integration/test_current_user.py::test_bad_token_is_rejected[forged] PASSED [ 26%]
tests/integration/test_current_user.py::test_bad_token_is_rejected[unknown-user] PASSED [ 27%]
tests/integration/test_current_user.py::test_bad_token_is_rejected[bad-sub] PASSED [ 28%]
tests/integration/test_current_user.py::test_me_returns_the_logged_in_user PASSED [ 29%]
tests/integration/test_event_repository.py::test_database_blocks_a_racing_duplicate_code PASSED [ 31%]
tests/integration/test_events_create.py::test_admin_creates_an_event PASSED [ 32%]
tests/integration/test_events_create.py::test_only_admins_can_create_events PASSED [ 33%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override0] PASSED [ 34%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override1] PASSED [ 35%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override2] PASSED [ 36%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override3] PASSED [ 37%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override4] PASSED [ 39%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override5] PASSED [ 40%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override6] PASSED [ 41%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override7] PASSED [ 42%]
tests/integration/test_events_create.py::test_invalid_event_is_rejected[override8] PASSED [ 43%]
tests/integration/test_events_create.py::test_event_in_the_past_is_rejected PASSED [ 44%]
tests/integration/test_events_create.py::test_event_code_must_be_unique[ROCK-01] PASSED [ 45%]
tests/integration/test_events_create.py::test_event_code_must_be_unique[  rock-01 ] PASSED [ 47%]
tests/integration/test_events_delete_and_seats.py::test_admin_deletes_an_event PASSED [ 48%]
tests/integration/test_events_delete_and_seats.py::test_admin_adds_seats PASSED [ 49%]
tests/integration/test_events_delete_and_seats.py::test_invalid_seat_count_is_rejected[0] PASSED [ 50%]
tests/integration/test_events_delete_and_seats.py::test_invalid_seat_count_is_rejected[-5] PASSED [ 51%]
tests/integration/test_events_delete_and_seats.py::test_invalid_seat_count_is_rejected[1.5] PASSED [ 52%]
tests/integration/test_events_delete_and_seats.py::test_invalid_seat_count_is_rejected[5] PASSED [ 54%]
tests/integration/test_events_delete_and_seats.py::test_invalid_seat_count_is_rejected[True] PASSED [ 55%]
tests/integration/test_events_delete_and_seats.py::test_only_admins_add_seats PASSED [ 56%]
tests/integration/test_events_delete_and_seats.py::test_no_seats_for_a_started_event PASSED [ 57%]
tests/integration/test_events_delete_and_seats.py::test_simultaneous_add_seats_are_not_lost PASSED [ 58%]
tests/integration/test_events_list.py::test_lists_only_upcoming_events_soonest_first PASSED [ 59%]
tests/integration/test_events_list.py::test_listing_events_requires_login PASSED [ 60%]
tests/integration/test_events_update.py::test_admin_updates_an_event_keeping_its_code PASSED [ 62%]
tests/integration/test_events_update.py::test_only_admins_can_update PASSED [ 63%]
tests/integration/test_events_update.py::test_unknown_event_cannot_be_updated PASSED [ 64%]
tests/integration/test_events_update.py::test_cannot_take_another_events_code PASSED [ 65%]
tests/integration/test_events_update.py::test_cannot_move_an_event_into_the_past PASSED [ 66%]
tests/integration/test_events_update.py::test_update_cannot_overwrite_seats PASSED [ 67%]
tests/integration/test_events_update.py::test_started_event_cannot_be_edited PASSED [ 68%]
tests/integration/test_login.py::test_valid_login_returns_an_expiring_jwt PASSED [ 70%]
tests/integration/test_login.py::test_wrong_password_and_unknown_email_look_identical PASSED [ 71%]
tests/integration/test_login.py::test_overlong_password_is_just_a_failed_login PASSED [ 72%]
tests/integration/test_register.py::test_register_returns_201_without_the_password PASSED [ 73%]
tests/integration/test_register.py::test_password_is_stored_hashed PASSED [ 74%]
tests/integration/test_register.py::test_duplicate_email_is_rejected_ignoring_case PASSED [ 75%]
tests/integration/test_register.py::test_invalid_registration_is_rejected[override0] PASSED [ 77%]
tests/integration/test_register.py::test_invalid_registration_is_rejected[override1] PASSED [ 78%]
tests/integration/test_register.py::test_invalid_registration_is_rejected[override2] PASSED [ 79%]
tests/integration/test_register.py::test_invalid_registration_is_rejected[override3] PASSED [ 80%]
tests/integration/test_register.py::test_public_registration_cannot_create_an_admin PASSED [ 81%]
tests/integration/test_search.py::test_search_by_partial_name_or_venue_ignoring_case PASSED [ 82%]
tests/integration/test_search.py::test_search_requires_login PASSED      [ 83%]
tests/integration/test_search.py::test_wildcard_characters_are_searched_literally PASSED [ 85%]
tests/integration/test_search.py::test_search_by_category PASSED         [ 86%]
tests/integration/test_search.py::test_search_by_price_range_inclusive PASSED [ 87%]
tests/integration/test_search.py::test_search_by_date_range PASSED       [ 88%]
tests/integration/test_search.py::test_filters_combine_with_and PASSED   [ 89%]
tests/integration/test_search.py::test_inverted_ranges_are_rejected[params0] PASSED [ 90%]
tests/integration/test_search.py::test_inverted_ranges_are_rejected[params1] PASSED [ 91%]
tests/integration/test_seed_admin.py::test_seed_creates_an_admin_who_can_log_in PASSED [ 93%]
tests/integration/test_user_repository.py::test_database_blocks_a_duplicate_that_slips_past_the_service PASSED [ 94%]
tests/unit/test_booking_rules.py::test_cannot_book_more_than_available PASSED [ 95%]
tests/unit/test_booking_rules.py::test_can_book_every_remaining_seat PASSED [ 96%]
tests/unit/test_booking_rules.py::test_cannot_book_once_the_event_has_started[starts_at0] PASSED [ 97%]
tests/unit/test_booking_rules.py::test_cannot_book_once_the_event_has_started[starts_at1] PASSED [ 98%]
tests/unit/test_booking_rules.py::test_unknown_event_cannot_be_booked PASSED [100%]

=============================== warnings summary ===============================
../../../../usr/local/lib/python3.12/dist-packages/fastapi/testclient.py:1
  /usr/local/lib/python3.12/dist-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.12.3-final-0 ________________

Name                                     Stmts   Miss  Cover   Missing
----------------------------------------------------------------------
app/__init__.py                              0      0   100%
app/api/__init__.py                          0      0   100%
app/api/deps.py                             28      0   100%
app/api/error_handlers.py                   10      0   100%
app/api/routers/__init__.py                  0      0   100%
app/api/routers/auth.py                     16      0   100%
app/api/routers/bookings.py                 12      0   100%
app/api/routers/events.py                   30      0   100%
app/core/__init__.py                         0      0   100%
app/core/clock.py                            5      0   100%
app/core/config.py                           7      0   100%
app/core/security.py                        22      0   100%
app/db/__init__.py                           0      0   100%
app/db/base.py                               3      0   100%
app/db/session.py                            9      0   100%
app/domain/__init__.py                       0      0   100%
app/domain/errors.py                        30      0   100%
app/main.py                                 18      2    89%   14-15
app/models/__init__.py                       0      0   100%
app/models/booking.py                       20      0   100%
app/models/event.py                         15      0   100%
app/models/user.py                          13      0   100%
app/repositories/__init__.py                 0      0   100%
app/repositories/booking_repository.py      17      0   100%
app/repositories/event_repository.py        52      0   100%
app/repositories/user_repository.py         20      0   100%
app/schemas/__init__.py                      0      0   100%
app/schemas/auth.py                         20      0   100%
app/schemas/booking.py                      13      0   100%
app/schemas/event.py                        51      0   100%
app/seed_admin.py                           21      4    81%   28-31
app/services/__init__.py                     0      0   100%
app/services/auth_service.py                24      0   100%
app/services/booking_service.py             41      0   100%
app/services/event_service.py               47      0   100%
app/services/ports.py                        9      0   100%
----------------------------------------------------------------------
TOTAL                                      553      6    99%
======================== 87 passed, 1 warning in 12.51s ========================
```

## Frontend (Vitest)
```

 RUN  v3.2.7 frontend

 ✓ src/components/booking.test.jsx > Book button is disabled when sold out 101ms
 ✓ src/components/booking.test.jsx > Book button is disabled once started 11ms
 ✓ src/components/booking.test.jsx > stepper stops at the seats left and updates the total 29ms
 ✓ src/lib/rules.test.js > booking rules in the UI > knows open, sold out and started events 1ms
 ✓ src/lib/rules.test.js > booking rules in the UI > keeps the stepper within 1 and the seats left 1ms
 ✓ src/lib/rules.test.js > booking rules in the UI > totals money without float drift 0ms
 ✓ src/lib/rules.test.js > booking rules in the UI > turns API errors into readable text 0ms

 Test Files  2 passed (2)
      Tests  7 passed (7)
   Start at  11:38:13
   Duration  2.64s (transform 176ms, setup 0ms, collect 425ms, tests 147ms, environment 1.02s, prepare 256ms)

```
