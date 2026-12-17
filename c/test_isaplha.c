#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>

int	ft_isalpha(int c)
{
	return ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z'));
}

int	main(void)
{
	printf("%i", ft_isalpha('6'));
	return (0);
}