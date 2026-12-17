#include <stdio.h>

int	main(void)
{
	int a = 6;
	int b = 7;

	int *ptr = a + b;
	printf("%d", ptr);
	return (0);
}