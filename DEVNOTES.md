## Current position

The custom `accounts.User` model is implemented, registered in Django admin,
and configured as `AUTH_USER_MODEL`.

`Campaign.user` is a required foreign key to the authenticated user.
Deleting a user cascades to their campaigns.

The repeatable `seed_demo_data` command creates or retrieves `demo_player`,
assigns the seeded Act 0 campaign to that user, and creates the campaign’s
caravan, caravan stockpile, camp stockpile, and starting Food/Water amounts.

Campaign API routes are under `/api/`. The seeded Act 0 campaign can be loaded
through `GET /api/campaigns/1/state/`.

The database has been reset and migrated from scratch. Local PostgreSQL is
healthy, migrations are applied, and the demo campaign is owned by
`demo_player`.

## Decision

Implement the custom user model before the start-campaign endpoint.

Act 0 is a fixed tutorial scenario. The start-campaign endpoint should
assign act-0-the-broken-road to the authenticated user rather than
accepting an arbitrary scenario slug from the client.

## Architecture decision

The Campaign is the player’s save.

User owns authentication and identity only. Game progression, resources,
heroes, caravan state, and story progress belong to Campaign and its
related models.

Act 0 is a fixed tutorial phase within a Campaign. Completing Act 0
transitions the same Campaign into the full game, retaining its related
state rather than creating a separate save.

## User model decision

Create accounts.User extending AbstractUser.

Keep User minimal for now. Add only account-level fields when there is a
clear need.

## Start campaign rule

POST /api/campaigns/ assigns act-0-the-broken-road to the authenticated
user. The client must not send or choose the user.

## Initial campaign state

A newly started Act 0 campaign begins with:

- Caravan name: The Last Road
- Survivor count: 30
- Carry capacity: 100
- Caravan stockpile capacity: 100
- Camp stockpile capacity: 0
- 40 Preserved Rations
- 40 Drinking Water

This leaves 20 available caravan capacity at the start.

## Active campaign rule

A user may have only one active campaign for
`act-0-the-broken-road`.

Attempting to start another active Act 0 campaign returns
`409 Conflict`.

Campaign reset is future scope. A reset flow may mark the existing
campaign as failed or abandoned and create a new active campaign for
the same user.

## Future scope: campaign reset

Allow a user to reset an Act 0 campaign.

Possible approach:
- Mark the existing campaign as `failed` or `abandoned`.
- Create a new active Act 0 campaign for the same user.
- Preserve the old campaign as historical save data, if desired.

## Next milestone

1. Add authentication endpoints or configure Django session authentication
   for the React frontend.

2. Implement `POST /api/campaigns/` for authenticated users.

3. The endpoint must:
   - Use `request.user` as the campaign owner.
   - Create a campaign using the fixed Act 0 scenario slug.
   - Create the initial caravan.
   - Create caravan and camp stockpiles.
   - Seed initial Food and Water amounts.
   - Return the created campaign state.

4. Prevent a user from starting multiple active Act 0 campaigns.

5. Update the React frontend to provide a “Start campaign” action.

6. Replace the hard-coded `CAMPAIGN_ID = 1` with the campaign ID returned by
   the creation endpoint or a “current campaign” endpoint.

7. Add API tests for:
   - Unauthenticated campaign creation.
   - Authenticated campaign creation.
   - Campaign ownership.
   - Duplicate active Act 0 campaign prevention.
   - Initial caravan and stockpile creation.