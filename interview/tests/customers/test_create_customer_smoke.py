import pytest
import logging as logger
import sys
import os

# Add the project root (two levels up) to sys.path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)


from interview.src.utilities.genericUtilities import generate_random_email_and_password


@pytest.mark.tcid29
def test_create_customer_only_email_password():
    logger.info("TEST: Create new customer with email and password only .")
    logger.debug("TEST: Create new customer with email and password only .")
    rand_info = generate_random_email_and_password()
    logger.info(rand_info)
    email = rand_info['email']
    password = rand_info['password']
    #create payload
    payload = {'email ': email ,'password':password}
    #make the call

    #verify status code of the call
    # verify email in the response
    # verify customer is created in database