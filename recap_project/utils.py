from typing import List, Union

def sottrazione(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Restituisce la sottrazione di due numeri.

    Parameters
    ----------
    a : int or float
        Il minuendo.
    b : int or float
        Il sottraendo.

    Returns
    -------
    int or float
        La differenza tra a e b.

    Examples
    --------
    >>> sottrazione(5, 3)
    2
    >>> sottrazione(2.5, 1.0)
    1.5
    """
    return a - b

def moltiplicazione(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Restituisce la moltiplicazione di due numeri.

    Parameters
    ----------
    a : int or float
        Il primo fattore.
    b : int or float
        Il secondo fattore.

    Returns
    -------
    int or float
        Il prodotto di a e b.

    Examples
    --------
    >>> moltiplicazione(2, 3)
    6
    >>> moltiplicazione(2.5, 4)
    10.0
    """
    return a * b