from typing import Any, List, Optional, Dict, Union
import requests
import models

class AbboveV2:
    def __init__(self, base_url: str, token: Optional[str] = None):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        if token:
            self.session.headers.update({'Authorization': f'Bearer {token}'})

    def _request(self, method: str, url: str, params: Optional[Dict] = None, json: Any = None) -> Any:
        response = self.session.request(method, url, params=params, json=json)
        response.raise_for_status()
        return response.json()

    def set_token(self, token: str):
        self.session.headers.update({'Authorization': f'Bearer {token}'})

    def login(self, login: models.Login) -> Any:
        """
        Authenticate user and get access token
        Authenticates a user with email, password, and API key to get a JWT access token

        :param login: 
        """
        url = f"{self.base_url}/users/login"
        params = None
        json_data = login.model_dump(by_alias=True) if hasattr(login, 'model_dump') else login
        return self._request('post', url, params=params, json=json_data)

    def patch_update_id(self, patch_update_id: models.PatchUpdateId) -> Any:
        """
        Updates the public ID of a resource
        Updates the public ID of a specified resource type. This operation is useful for maintaining consistency between internal and external systems.

        :param patch_update_id: 
        """
        url = f"{self.base_url}/update-id"
        params = None
        json_data = patch_update_id.model_dump(by_alias=True) if hasattr(patch_update_id, 'model_dump') else patch_update_id
        return self._request('patch', url, params=params, json=json_data)

    def get_api_logs(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Retrieves the list of API logs
        Returns a paginated list of API logs for the authenticated user's company. Logs are ordered by most recent first.

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/api-logs"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_dummy_users(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of dummyUsers
        Retrieves a paginated list of dummyUsers ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/dummy-users"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def post_dummy_users(self, post_dummy_users: models.PostDummyUsers) -> Any:
        """
        Create new dummyUsers
        Creates one or more dummyUsers. If a public ID already exists, it will be skipped and reported in the response.

        :param post_dummy_users: 
        """
        url = f"{self.base_url}/dummy-users"
        params = None
        json_data = post_dummy_users.model_dump(by_alias=True) if hasattr(post_dummy_users, 'model_dump') else post_dummy_users
        return self._request('post', url, params=params, json=json_data)

    def patch_dummy_users(self, patch_dummy_users: models.PatchDummyUsers) -> Any:
        """
        Update dummyUsers
        Updates one or more dummyUsers. If a public ID does not exist, it will be skipped and reported in the response.

        :param patch_dummy_users: 
        """
        url = f"{self.base_url}/dummy-users"
        params = None
        json_data = patch_dummy_users.model_dump(by_alias=True) if hasattr(patch_dummy_users, 'model_dump') else patch_dummy_users
        return self._request('patch', url, params=params, json=json_data)

    def patch_dummy_users_id(self, id: str, patch_dummy_users_id: models.PatchDummyUsersId) -> Any:
        """
        Update a single dummyUser
        Updates a single dummyUser by ID

        :param id: 
        :param patch_dummy_users_id: 
        """
        url = f"{self.base_url}/dummy-users/{id}"
        params = None
        json_data = patch_dummy_users_id.model_dump(by_alias=True) if hasattr(patch_dummy_users_id, 'model_dump') else patch_dummy_users_id
        return self._request('patch', url, params=params, json=json_data)

    def get_company_memberships(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of company memberships
        Retrieves a paginated list of company memberships ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/company-memberships"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def post_company_memberships(self, post_company_memberships: models.PostCompanyMemberships) -> Any:
        """
        
        Create company memberships

        :param post_company_memberships: 
        """
        url = f"{self.base_url}/company-memberships"
        params = None
        json_data = post_company_memberships.model_dump(by_alias=True) if hasattr(post_company_memberships, 'model_dump') else post_company_memberships
        return self._request('post', url, params=params, json=json_data)

    def patch_company_memberships_bulk_update(self, patch_company_memberships_bulk_update: models.PatchCompanyMembershipsBulkUpdate) -> Any:
        """
        
        Bulk update company memberships

        :param patch_company_memberships_bulk_update: 
        """
        url = f"{self.base_url}/company-memberships/bulk-update"
        params = None
        json_data = patch_company_memberships_bulk_update.model_dump(by_alias=True) if hasattr(patch_company_memberships_bulk_update, 'model_dump') else patch_company_memberships_bulk_update
        return self._request('patch', url, params=params, json=json_data)

    def patch_company_memberships_id(self, id: str, patch_company_memberships_id: models.PatchCompanyMembershipsId) -> Any:
        """
        
        Update company membership

        :param id: 
        :param patch_company_memberships_id: 
        """
        url = f"{self.base_url}/company-memberships/{id}"
        params = None
        json_data = patch_company_memberships_id.model_dump(by_alias=True) if hasattr(patch_company_memberships_id, 'model_dump') else patch_company_memberships_id
        return self._request('patch', url, params=params, json=json_data)

    def delete_company_memberships_id(self, id: str) -> Any:
        """
        
        Delete company membership

        :param id: Company membership identifier
        """
        url = f"{self.base_url}/company-memberships/{id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def get_company_units(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        
        List company units

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/company-units"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def post_company_units(self, post_company_units: models.PostCompanyUnits) -> Any:
        """
        
        Create company units

        :param post_company_units: 
        """
        url = f"{self.base_url}/company-units"
        params = None
        json_data = post_company_units.model_dump(by_alias=True) if hasattr(post_company_units, 'model_dump') else post_company_units
        return self._request('post', url, params=params, json=json_data)

    def patch_company_units(self, patch_company_units: models.PatchCompanyUnits) -> Any:
        """
        
        Update company units

        :param patch_company_units: 
        """
        url = f"{self.base_url}/company-units"
        params = None
        json_data = patch_company_units.model_dump(by_alias=True) if hasattr(patch_company_units, 'model_dump') else patch_company_units
        return self._request('patch', url, params=params, json=json_data)

    def patch_company_units_id(self, id: str, patch_company_units_id: models.PatchCompanyUnitsId) -> Any:
        """
        
        Update company unit

        :param id: 
        :param patch_company_units_id: 
        """
        url = f"{self.base_url}/company-units/{id}"
        params = None
        json_data = patch_company_units_id.model_dump(by_alias=True) if hasattr(patch_company_units_id, 'model_dump') else patch_company_units_id
        return self._request('patch', url, params=params, json=json_data)

    def delete_company_units_id(self, id: str) -> Any:
        """
        
        Delete company unit

        :param id: 
        """
        url = f"{self.base_url}/company-units/{id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def get_estate_assets(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of estate assets
        Retrieves a paginated list of estate assets ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/estate-assets"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_real_estates(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of real estate assets
        Retrieves a paginated list of real estate assets ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/real-estates"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_liabilities(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of liabilities
        Retrieves a paginated list of liabilities ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/liabilities"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_insurances(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of insurances
        Retrieves a paginated list of insurances ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/insurances"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_investments(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of investments
        Retrieves a paginated list of investments ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/investments"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_accounts(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of accounts
        Retrieves a paginated list of accounts ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/accounts"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_other_assets(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of other assets
        Retrieves a paginated list of other assets ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/other_assets"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_estate_objects(self, page: int = None, per_page: int = None, fields: str = None, type: str = None, category: str = None, api_only: bool = None) -> Any:
        """
        Get a list of estate objects
        Retrieves a paginated list of estate objects (assets, liabilities, insurances) ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        :param type: Filter by estate object type
        :param category: Filter by estate object category
        :param api_only: Filter by api only
        """
        url = f"{self.base_url}/estate-objects"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
            'type': type,
            'category': category,
            'apiOnly': api_only,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_group_memberships(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of group memberships
        Retrieves a paginated list of group memberships ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/group-memberships"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def post_groups_group_id_asset_ownerships(self, group_id: str, post_groups_group_id_asset_ownerships: models.PostGroupsGroupIdAssetOwnerships) -> Any:
        """
        Reset asset ownerships for a group
        Resets asset ownerships for a specific group

        :param group_id: 
        :param post_groups_group_id_asset_ownerships: 
        """
        url = f"{self.base_url}/groups/{group_id}/asset-ownerships"
        params = None
        json_data = post_groups_group_id_asset_ownerships.model_dump(by_alias=True) if hasattr(post_groups_group_id_asset_ownerships, 'model_dump') else post_groups_group_id_asset_ownerships
        return self._request('post', url, params=params, json=json_data)

    def get_groups_group_id_insurances(self, group_id: str, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        List insurance policies for a group
        Retrieves all insurance policies associated with a group

:param group_id: 
        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/insurances"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def post_groups_group_id_insurances(self, group_id: str, post_groups_group_id_insurances: models.PostGroupsGroupIdInsurances) -> Any:
        """
        Create a new insurance policy
        Creates a new insurance policy for a group

:param group_id: 
        :param post_groups_group_id_insurances: 
        """
        url = f"{self.base_url}/groups/{group_id}/insurances"
        params = None
        json_data = post_groups_group_id_insurances.model_dump(by_alias=True) if hasattr(post_groups_group_id_insurances, 'model_dump') else post_groups_group_id_insurances
        return self._request('post', url, params=params, json=json_data)

    def patch_groups_group_id_insurances(self, group_id: str, patch_groups_group_id_insurances: models.PatchGroupsGroupIdInsurances) -> Any:
        """
        Update insurance policies
        Updates one or more insurance policies for a group

        :param group_id: 
        :param patch_groups_group_id_insurances: 
        """
        url = f"{self.base_url}/groups/{group_id}/insurances"
        params = None
        json_data = patch_groups_group_id_insurances.model_dump(by_alias=True) if hasattr(patch_groups_group_id_insurances, 'model_dump') else patch_groups_group_id_insurances
        return self._request('patch', url, params=params, json=json_data)

    def get_groups_group_id_insurances_insurance_id(self, group_id: str, insurance_id: str, fields: str = None) -> Any:
        """
        Get a specific insurance policy
        Retrieves a specific insurance policy by its ID

        :param group_id: 
        :param insurance_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/insurances/{insurance_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_insurances_insurance_id(self, group_id: str, insurance_id: str, patch_groups_group_id_insurances_insurance_id: models.PatchGroupsGroupIdInsurancesInsuranceId) -> Any:
        """
        Update an insurance policy
        Updates a specific insurance policy by its ID

        :param group_id: 
        :param insurance_id: 
        :param patch_groups_group_id_insurances_insurance_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/insurances/{insurance_id}"
        params = None
        json_data = patch_groups_group_id_insurances_insurance_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id_insurances_insurance_id, 'model_dump') else patch_groups_group_id_insurances_insurance_id
        return self._request('patch', url, params=params, json=json_data)

    def delete_groups_group_id_insurances_insurance_id(self, group_id: str, insurance_id: str) -> Any:
        """
        Delete an insurance policy
        Deletes a specific insurance policy

        :param group_id: 
        :param insurance_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/insurances/{insurance_id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def post_groups_group_id_investments(self, group_id: str, post_groups_group_id_investments: models.PostGroupsGroupIdInvestments) -> Any:
        """
        Create a new investment asset
        Creates a new investment asset for a group

        :param group_id: 
        :param post_groups_group_id_investments: 
        """
        url = f"{self.base_url}/groups/{group_id}/investments"
        params = None
        json_data = post_groups_group_id_investments.model_dump(by_alias=True) if hasattr(post_groups_group_id_investments, 'model_dump') else post_groups_group_id_investments
        return self._request('post', url, params=params, json=json_data)

    def get_groups_group_id_investments(self, group_id: str, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        List investment assets for a group
        Retrieves all investment assets associated with a group

        :param group_id: 
        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/investments"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_investments(self, group_id: str, patch_groups_group_id_investments: models.PatchGroupsGroupIdInvestments) -> Any:
        """
        Update investment assets
        Updates one or more investment assets for a group

        :param group_id: 
        :param patch_groups_group_id_investments: 
        """
        url = f"{self.base_url}/groups/{group_id}/investments"
        params = None
        json_data = patch_groups_group_id_investments.model_dump(by_alias=True) if hasattr(patch_groups_group_id_investments, 'model_dump') else patch_groups_group_id_investments
        return self._request('patch', url, params=params, json=json_data)

    def patch_groups_group_id_investments_investment_id(self, group_id: str, investment_id: str, patch_groups_group_id_investments_investment_id: models.PatchGroupsGroupIdInvestmentsInvestmentId) -> Any:
        """
        Update a specific investment asset
        Updates a specific investment asset by its ID

        :param group_id: 
        :param investment_id: 
        :param patch_groups_group_id_investments_investment_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/investments/{investment_id}"
        params = None
        json_data = patch_groups_group_id_investments_investment_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id_investments_investment_id, 'model_dump') else patch_groups_group_id_investments_investment_id
        return self._request('patch', url, params=params, json=json_data)

    def get_groups_group_id_investments_investment_id(self, group_id: str, investment_id: str, fields: str = None) -> Any:
        """
        Get a specific investment asset
        Retrieves a specific investment asset by its ID

        :param group_id: 
        :param investment_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/investments/{investment_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def delete_groups_group_id_investments_investment_id(self, group_id: str, investment_id: str) -> Any:
        """
        Delete an investment asset
        Deletes a specific investment asset

        :param group_id: 
        :param investment_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/investments/{investment_id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def post_groups_group_id_accounts(self, group_id: str, post_groups_group_id_accounts: models.PostGroupsGroupIdAccounts) -> Any:
        """
        Create a new account asset
        Creates a new account asset for a group

        :param group_id: 
        :param post_groups_group_id_accounts: 
        """
        url = f"{self.base_url}/groups/{group_id}/accounts"
        params = None
        json_data = post_groups_group_id_accounts.model_dump(by_alias=True) if hasattr(post_groups_group_id_accounts, 'model_dump') else post_groups_group_id_accounts
        return self._request('post', url, params=params, json=json_data)

    def get_groups_group_id_accounts(self, group_id: str, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        List account assets for a group
        Retrieves all account assets associated with a group

        :param group_id: 
        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/accounts"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_accounts(self, group_id: str, patch_groups_group_id_accounts: models.PatchGroupsGroupIdAccounts) -> Any:
        """
        Update account assets
        Updates one or more account assets for a group

        :param group_id: 
        :param patch_groups_group_id_accounts: 
        """
        url = f"{self.base_url}/groups/{group_id}/accounts"
        params = None
        json_data = patch_groups_group_id_accounts.model_dump(by_alias=True) if hasattr(patch_groups_group_id_accounts, 'model_dump') else patch_groups_group_id_accounts
        return self._request('patch', url, params=params, json=json_data)

    def patch_groups_group_id_accounts_account_id(self, group_id: str, account_id: str, patch_groups_group_id_accounts_account_id: models.PatchGroupsGroupIdAccountsAccountId) -> Any:
        """
        Update a specific account asset
        Updates a specific account asset by its ID

        :param group_id: 
        :param account_id: 
        :param patch_groups_group_id_accounts_account_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/accounts/{account_id}"
        params = None
        json_data = patch_groups_group_id_accounts_account_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id_accounts_account_id, 'model_dump') else patch_groups_group_id_accounts_account_id
        return self._request('patch', url, params=params, json=json_data)

    def get_groups_group_id_accounts_account_id(self, group_id: str, account_id: str, fields: str = None) -> Any:
        """
        Get a specific account asset
        Retrieves a specific account asset by its ID

        :param group_id: 
        :param account_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/accounts/{account_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def delete_groups_group_id_accounts_account_id(self, group_id: str, account_id: str) -> Any:
        """
        Delete an account asset
        Deletes a specific account asset

        :param group_id: 
        :param account_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/accounts/{account_id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def post_groups_group_id_other_assets(self, group_id: str, post_groups_group_id_other_assets: models.PostGroupsGroupIdOtherAssets) -> Any:
        """
        Create a new other asset
        Creates a new other asset for a group.

        :param group_id: 
        :param post_groups_group_id_other_assets: 
        """
        url = f"{self.base_url}/groups/{group_id}/other_assets"
        params = None
        json_data = post_groups_group_id_other_assets.model_dump(by_alias=True) if hasattr(post_groups_group_id_other_assets, 'model_dump') else post_groups_group_id_other_assets
        return self._request('post', url, params=params, json=json_data)

    def get_groups_group_id_other_assets(self, group_id: str, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        List other assets for a group
        Retrieves all other assets associated with a group

        :param group_id: 
        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/other_assets"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_other_assets(self, group_id: str, patch_groups_group_id_other_assets: models.PatchGroupsGroupIdOtherAssets) -> Any:
        """
        Update other assets
        Updates one or more other assets for a group

        :param group_id: 
        :param patch_groups_group_id_other_assets: 
        """
        url = f"{self.base_url}/groups/{group_id}/other_assets"
        params = None
        json_data = patch_groups_group_id_other_assets.model_dump(by_alias=True) if hasattr(patch_groups_group_id_other_assets, 'model_dump') else patch_groups_group_id_other_assets
        return self._request('patch', url, params=params, json=json_data)

    def patch_groups_group_id_other_assets_other_asset_id(self, group_id: str, other_asset_id: str, patch_groups_group_id_other_assets_other_asset_id: models.PatchGroupsGroupIdOtherAssetsOtherAssetId) -> Any:
        """
        Update a specific other asset
        Updates a specific other asset by its ID

        :param group_id: 
        :param other_asset_id: 
        :param patch_groups_group_id_other_assets_other_asset_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/other_assets/{other_asset_id}"
        params = None
        json_data = patch_groups_group_id_other_assets_other_asset_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id_other_assets_other_asset_id, 'model_dump') else patch_groups_group_id_other_assets_other_asset_id
        return self._request('patch', url, params=params, json=json_data)

    def get_groups_group_id_other_assets_other_asset_id(self, group_id: str, other_asset_id: str, fields: str = None) -> Any:
        """
        Get a specific other asset
        Retrieves a specific other asset by its ID

        :param group_id: 
        :param other_asset_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/other_assets/{other_asset_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def delete_groups_group_id_other_assets_other_asset_id(self, group_id: str, other_asset_id: str) -> Any:
        """
        Delete an other asset
        Deletes a specific other asset

        :param group_id: 
        :param other_asset_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/other_assets/{other_asset_id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def post_groups_group_id_liabilities(self, group_id: str, post_groups_group_id_liabilities: models.PostGroupsGroupIdLiabilities) -> Any:
        """
        Create new liabilities
        Creates one or more liabilities for a group

        :param group_id: 
        :param post_groups_group_id_liabilities: 
        """
        url = f"{self.base_url}/groups/{group_id}/liabilities"
        params = None
        json_data = post_groups_group_id_liabilities.model_dump(by_alias=True) if hasattr(post_groups_group_id_liabilities, 'model_dump') else post_groups_group_id_liabilities
        return self._request('post', url, params=params, json=json_data)

    def get_groups_group_id_liabilities(self, group_id: str, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        List liabilities for a group
        Retrieves all liabilities associated with a group

        :param group_id: 
        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/liabilities"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_liabilities(self, group_id: str, patch_groups_group_id_liabilities: models.PatchGroupsGroupIdLiabilities) -> Any:
        """
        Update liabilities
        Updates one or more liabilities for a group

        :param group_id: 
        :param patch_groups_group_id_liabilities: 
        """
        url = f"{self.base_url}/groups/{group_id}/liabilities"
        params = None
        json_data = patch_groups_group_id_liabilities.model_dump(by_alias=True) if hasattr(patch_groups_group_id_liabilities, 'model_dump') else patch_groups_group_id_liabilities
        return self._request('patch', url, params=params, json=json_data)

    def patch_groups_group_id_liabilities_liability_id(self, group_id: str, liability_id: str, patch_groups_group_id_liabilities_liability_id: models.PatchGroupsGroupIdLiabilitiesLiabilityId) -> Any:
        """
        Update a specific liability
        Updates a specific liability by its ID

        :param group_id: 
        :param liability_id: 
        :param patch_groups_group_id_liabilities_liability_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/liabilities/{liability_id}"
        params = None
        json_data = patch_groups_group_id_liabilities_liability_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id_liabilities_liability_id, 'model_dump') else patch_groups_group_id_liabilities_liability_id
        return self._request('patch', url, params=params, json=json_data)

    def get_groups_group_id_liabilities_liability_id(self, group_id: str, liability_id: str, fields: str = None) -> Any:
        """
        Get a specific liability
        Retrieves a specific liability by its ID

        :param group_id: 
        :param liability_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/liabilities/{liability_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def delete_groups_group_id_liabilities_liability_id(self, group_id: str, liability_id: str) -> Any:
        """
        Delete a liability
        Deletes a specific liability

        :param group_id: 
        :param liability_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/liabilities/{liability_id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def post_groups_group_id_real_estates(self, group_id: str, post_groups_group_id_real_estates: models.PostGroupsGroupIdRealEstates) -> Any:
        """
        Create a new real estate asset
        Creates a new real estate asset for a group

        :param group_id: 
        :param post_groups_group_id_real_estates: 
        """
        url = f"{self.base_url}/groups/{group_id}/real-estates"
        params = None
        json_data = post_groups_group_id_real_estates.model_dump(by_alias=True) if hasattr(post_groups_group_id_real_estates, 'model_dump') else post_groups_group_id_real_estates
        return self._request('post', url, params=params, json=json_data)

    def get_groups_group_id_real_estates(self, group_id: str, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        List real estate assets for a group
        Retrieves all real estate assets associated with a group

        :param group_id: 
        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/real-estates"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_real_estates(self, group_id: str, patch_groups_group_id_real_estates: models.PatchGroupsGroupIdRealEstates) -> Any:
        """
        Update real estate assets
        Updates one or more real estate assets for a group

        :param group_id: 
        :param patch_groups_group_id_real_estates: 
        """
        url = f"{self.base_url}/groups/{group_id}/real-estates"
        params = None
        json_data = patch_groups_group_id_real_estates.model_dump(by_alias=True) if hasattr(patch_groups_group_id_real_estates, 'model_dump') else patch_groups_group_id_real_estates
        return self._request('patch', url, params=params, json=json_data)

    def patch_groups_group_id_real_estates_real_estate_id(self, group_id: str, real_estate_id: str, patch_groups_group_id_real_estates_real_estate_id: models.PatchGroupsGroupIdRealEstatesRealEstateId) -> Any:
        """
        Update a specific real estate asset
        Updates a specific real estate asset by its ID

        :param group_id: 
        :param real_estate_id: 
        :param patch_groups_group_id_real_estates_real_estate_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/real-estates/{real_estate_id}"
        params = None
        json_data = patch_groups_group_id_real_estates_real_estate_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id_real_estates_real_estate_id, 'model_dump') else patch_groups_group_id_real_estates_real_estate_id
        return self._request('patch', url, params=params, json=json_data)

    def get_groups_group_id_real_estates_real_estate_id(self, group_id: str, real_estate_id: str, fields: str = None) -> Any:
        """
        Get a specific real estate asset
        Retrieves a specific real estate asset by its ID

        :param group_id: 
        :param real_estate_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}/real-estates/{real_estate_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def delete_groups_group_id_real_estates_real_estate_id(self, group_id: str, real_estate_id: str) -> Any:
        """
        Delete a real estate asset
        Deletes a specific real estate asset

        :param group_id: 
        :param real_estate_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/real-estates/{real_estate_id}"
        params = None
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def get_groups_group_id_family(self, group_id: str) -> Any:
        """
        Get family of a group
        Retrieves the family of a group

        :param group_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/family"
        params = None
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def get_groups_group_id_estate(self, group_id: str) -> Any:
        """
        Get estate of a group
        Retrieves the estate of a group

        :param group_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/estate"
        params = None
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id_activate(self, group_id: str) -> Any:
        """
        Activate a group
        Activates a group and optionally activates tools if company settings allow

        :param group_id: 
        """
        url = f"{self.base_url}/groups/{group_id}/activate"
        params = None
        json_data = None
        return self._request('patch', url, params=params, json=json_data)

    def delete_groups_group_id(self, group_id: str, days: int = None) -> Any:
        """
        Mark group for deletion
        Marks a group for deletion with optional days parameter

        :param group_id: 
        :param days: Days until deletion
        """
        url = f"{self.base_url}/groups/{group_id}"
        params = {
            'days': days,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('delete', url, params=params, json=json_data)

    def get_groups_group_id(self, group_id: str, fields: str = None) -> Any:
        """
        Get a group
        Retrieves a group

        :param group_id: 
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups/{group_id}"
        params = {
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def patch_groups_group_id(self, group_id: str, patch_groups_group_id: models.PatchGroupsGroupId) -> Any:
        """
        Update a group
        Updates a group

        :param group_id: 
        :param patch_groups_group_id: 
        """
        url = f"{self.base_url}/groups/{group_id}"
        params = None
        json_data = patch_groups_group_id.model_dump(by_alias=True) if hasattr(patch_groups_group_id, 'model_dump') else patch_groups_group_id
        return self._request('patch', url, params=params, json=json_data)

    def post_groups_draft(self, post_groups_draft: models.PostGroupsDraft) -> Any:
        """
        Draft a group
        Drafts a group

        :param post_groups_draft: 
        """
        url = f"{self.base_url}/groups/draft"
        params = None
        json_data = post_groups_draft.model_dump(by_alias=True) if hasattr(post_groups_draft, 'model_dump') else post_groups_draft
        return self._request('post', url, params=params, json=json_data)

    def get_groups(self, page: int = None, per_page: int = None, fields: str = None) -> Any:
        """
        Get a list of groups
        Retrieves a paginated list of groups ordered by public ID

        :param page: Page number
        :param per_page: Page size
        :param fields: comma separated list of fields to return
        """
        url = f"{self.base_url}/groups"
        params = {
            'page': page,
            'per_page': per_page,
            'fields': fields,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

    def post_groups(self, post_groups: models.PostGroups) -> Any:
        """
        Create a new group
        Creates a new group with the provided data

        :param post_groups: 
        """
        url = f"{self.base_url}/groups"
        params = None
        json_data = post_groups.model_dump(by_alias=True) if hasattr(post_groups, 'model_dump') else post_groups
        return self._request('post', url, params=params, json=json_data)

    def check_if_alive(self, meta_file_name: str = None) -> Any:
        """
        Check if the API connection is alive
        Simple health check endpoint to verify the API is responding

        :param meta_file_name: File name
        """
        url = f"{self.base_url}/is-alive"
        params = {
            'meta[fileName]': meta_file_name,
        }
        params = {k: v for k, v in params.items() if v is not None}
        json_data = None
        return self._request('get', url, params=params, json=json_data)

