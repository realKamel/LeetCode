# Solution

1. Key Insight: Work Backwards from the Destination
   The critical observation is that a car can only be caught from behind, never from ahead. If Car A is behind Car B and Car A is faster, Car A will eventually catch Car B and they become one fleet traveling at Car B's speed.
   Working backwards from the target (right-to-left by position) lets you determine which cars will "block" or "lead" fleets.

2. Why Sorting by Position Matters
   You sort cars by their starting position. This lets you process them in spatial order — from the car closest to the target backwards to the car farthest from the target.

3. The Core Logic: carTime Comparison
   For each car, you calculate:

   ```csharp
   var carTime = (target - position) / speed;
   ```

   When processing from right-to-left:
   If the current car's time_to_target is greater than the fastest time seen so far (aheadCarTime), it means this car is slower than all cars ahead of it. It will never catch up, so it forms a new fleet.
   If the current car's time_to_target is less than or equal to the fastest time seen, it means this car is faster and will catch up to the fleet ahead, merging into it.
