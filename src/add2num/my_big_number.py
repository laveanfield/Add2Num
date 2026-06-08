from add2num.utils.logger import get_logger
import array
import collections

 
logger = get_logger(__name__)

class MyBigNumber:
    """
    Cộng hai số nguyên dương lớn tùy ý được biểu diễn dưới dạng chuỗi.

    Attributes:
        Không có thuộc tính instance.
    """
    def sum(self, stn1: str, stn2: str) -> str:
        """
        Cộng theo phương pháp 1.

        Args:
            stn1: Chuỗi biểu diễn số nguyên dương thứ nhất.
            stn2: Chuỗi biểu diễn số nguyên dương thứ hai.
 
        Returns:
            Chuỗi biểu diễn tổng của stn1 và stn2.
        """
        result = []
        carry = 0
        i, j = len(stn1) - 1, len(stn2) - 1
        step = 1

        while i >= 0 or j >= 0 or carry:
            d1 = int(stn1[i]) if i >= 0 else 0
            d2 = int(stn2[j]) if j >= 0 else 0

            carry_in = carry
            digit_sum = d1 + d2 + carry_in

            result.append(str(digit_sum % 10))
            carry = digit_sum // 10

            logger.debug(
                "step %d: %d + %d + carry(%d) = %d (carry %d)",
                step, d1, d2, carry_in, digit_sum, carry
            )

            i -= 1
            j -= 1
            step += 1

        final_result = ''.join(reversed(result))

        logger.info("Final result: '%s' + '%s' = '%s'", stn1, stn2, final_result)

        return final_result
    
    def sum1(self, stn1: str, stn2: str) -> str:
        """
        Cộng theo phương pháp 2.

        Args:
            stn1: Chuỗi biểu diễn số nguyên dương thứ nhất.
            stn2: Chuỗi biểu diễn số nguyên dương thứ hai.
 
        Returns:
            Chuỗi biểu diễn tổng của stn1 và stn2.
        """
        max_len = max(len(stn1), len(stn2)) + 1
        result = array.array('B', [0] * max_len)

        carry = 0
        i, j = len(stn1) - 1, len(stn2) - 1
        wrt_pos = max_len - 1
        step = 1

        while i >= 0 or j >= 0 or carry:
            d1 = int(stn1[i]) if i >= 0 else 0
            d2 = int(stn2[j]) if j >= 0 else 0

            carry_in = carry
            digit_sum = d1 + d2 + carry_in

            result[wrt_pos] = digit_sum % 10
            carry = digit_sum // 10

            logger.debug(
                "step %d: %d + %d + carry(%d) = %d (carry %d)",
                step, d1, d2, carry_in, digit_sum, carry
            )

            i -= 1
            j -= 1
            wrt_pos -= 1
            step += 1

        start = wrt_pos + 1
        final_result = ''.join(str(d) for d in result[start:])

        logger.info("Final result: '%s' + '%s' = '%s'", stn1, stn2, final_result)

        return final_result
    
    def sum2(self, stn1: str, stn2: str) -> str:
        """
        Cộng theo phương pháp 3.

        Args:
            stn1: Chuỗi biểu diễn số nguyên dương thứ nhất.
            stn2: Chuỗi biểu diễn số nguyên dương thứ hai.
 
        Returns:
            Chuỗi biểu diễn tổng của stn1 và stn2.
        """
        result = collections.deque()
        carry = 0
        i, j = len(stn1) - 1, len(stn2) - 1
        step = 1

        while i >= 0 or j >= 0 or carry:
            d1 = int(stn1[i]) if i >= 0 else 0
            d2 = int(stn2[j]) if j >= 0 else 0

            carry_in = carry
            digit_sum = d1 + d2 + carry_in

            result.appendleft(str(digit_sum % 10))
            carry = digit_sum // 10

            logger.debug(
                "step %d: %d + %d + carry(%d) = %d (carry %d)",
                step, d1, d2, carry_in, digit_sum, carry
            )

            i -= 1
            j -= 1
            step += 1

        final_result = ''.join(result)

        logger.info("Final result: '%s' + '%s' = '%s'", stn1, stn2, final_result)

        return final_result

        
