int CarFleet(int target, int[] position, int[] speed)
{
    if (position.Length == 1)
    {
        return 1;
    }

    int fleetCount = 0;

    var cars = position
    .Zip(speed, (p, s) => (p, s))
    .OrderByDescending(x => x.p)
    .ToArray();

    var aheadCarTime = double.MinValue;

    for (var i = 0; i < cars.Length; i++)
    {
        var (p, s) = cars[i];
        var carTime = (double)(target - p) / s;
        if (aheadCarTime < carTime)
        {
            aheadCarTime = carTime;
            fleetCount++;
        }
    }
    return fleetCount;
}
var result1 = CarFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]);
var result2 = CarFleet(10, [3], [3]);
var result3 = CarFleet(100, [0, 2, 4], [4, 2, 1]);
var result4 = CarFleet(10, [6, 8], [3, 2]);
// Console.WriteLine(result1, result2, result3, result4);