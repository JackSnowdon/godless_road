## Current position

Campaign API routes are under /api/. A seeded Act 0 campaign can be
loaded through GET /api/campaigns/1/state/.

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

## Next milestone

1. Create accounts.User extending AbstractUser.
2. Set AUTH_USER_MODEL.
3. Add Campaign.user ownership.
4. Update seed_demo_data to assign the seeded campaign to a demo user.
5. Implement POST /api/campaigns/ for authenticated users.