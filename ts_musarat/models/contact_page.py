# -*- coding: utf-8 -*-
from odoo import models, fields


class ResPartner(models.Model):
    _inherit = 'res.partner'

    department_info_ids = fields.One2many(
        'res.partner.department.info',
        'partner_id',
        string='Department Information'
    )

    position_info_ids = fields.One2many(
        'res.partner.position.info',
        'partner_id',
        string='Position Information'
    )

    mep_engineering_ids = fields.One2many(
        'res.partner.mep.engineering',
        'partner_id',
        string='MEP Engineering Information'
    )

    security_department_ids = fields.One2many(
        'res.partner.security.department',
        'partner_id',
        string='Security Department Information'
    )

    contracts_legal_ids = fields.One2many(
        'res.partner.contracts.legal',
        'partner_id',
        string='Contracts Legal Department Information'
    )

    project_facility_ids = fields.One2many(
        'res.partner.project.facility',
        'partner_id',
        string='Project Facility Information'
    )


class PartnerDepartmentInfo(models.Model):
    _name = 'res.partner.department.info'
    _description = 'Partner Department Information'

    partner_id = fields.Many2one(
        'res.partner',
        string='Partner',
        required=True,
        ondelete='cascade'
    )

    department_id = fields.Many2one(
        'hr.department',
        string='Department',
        required=False
    )

    contact_person_id = fields.Many2one(
        'res.partner',
        string='Contact',
        required=False
    )

    name = fields.Char(
        string='Name',
        required=False
    )


class PartnerPositionInfo(models.Model):
    _name = 'res.partner.position.info'
    _description = 'Partner Position Information'

    partner_id = fields.Many2one(
        'res.partner',
        string='Partner',
        required=True,
        ondelete='cascade'
    )

    position_id = fields.Many2one(
        'hr.job',
        string='Position',
        required=False
    )

    name = fields.Char(
        string='Name',
        required=False
    )

    contact_person_id = fields.Many2one(
        'res.partner',
        string='Contact',
        required=False
    )


class PartnerMEPEngineering(models.Model):
    _name = 'res.partner.mep.engineering'
    _description = 'Partner MEP Engineering Department'

    partner_id = fields.Many2one(
        'res.partner',
        string='Partner',
        required=True,
        ondelete='cascade'
    )

    position_id = fields.Many2one(
        'hr.job',
        string='Position',
        required=False
    )

    name = fields.Char(
        string='Name',
        required=False
    )

    contact_person_id = fields.Many2one(
        'res.partner',
        string='Contact',
        required=False
    )


class PartnerSecurityDepartment(models.Model):
    _name = 'res.partner.security.department'
    _description = 'Partner Security Department'

    partner_id = fields.Many2one(
        'res.partner',
        string='Partner',
        required=True,
        ondelete='cascade'
    )

    position_id = fields.Many2one(
        'hr.job',
        string='Position',
        required=False
    )

    name = fields.Char(
        string='Name',
        required=False
    )

    contact_person_id = fields.Many2one(
        'res.partner',
        string='Contact',
        required=False
    )

    class PartnerContractsLegal(models.Model):
        _name = 'res.partner.contracts.legal'
        _description = 'Partner Contracts Legal Department'

        partner_id = fields.Many2one(
            'res.partner',
            string='Partner',
            required=True,
            ondelete='cascade'
        )

        position_id = fields.Many2one(
            'hr.job',
            string='Position',
            required=False
        )

        name = fields.Char(
            string='Name',
            required=False
        )

        contact_person_id = fields.Many2one(
            'res.partner',
            string='Contact',
            required=False
        )

    class PartnerProjectFacility(models.Model):
        _name = 'res.partner.project.facility'
        _description = 'Partner Project Facility Information'

        partner_id = fields.Many2one(
            'res.partner',
            string='Partner',
            required=True,
            ondelete='cascade'
        )

        sr_no = fields.Char(
            string='S.R',
            required=False
        )

        project_facility = fields.Char(
            string='Project / Facility',
            required=False
        )

        name = fields.Char(
            string='Name',
            required=False
        )

        consultant_pmc = fields.Char(
            string='Consultant / PMC',
            required=False
        )

        location = fields.Char(
            string='Location',
            required=False
        )

        start_date = fields.Char(
            string='Start Date',
            required=False
        )

        end_date = fields.Char(
            string='End Date',
            required=False
        )

        status_progress = fields.Char(
            string='Status / Progress',
            required=False
        )

        project_value = fields.Char(
            string='Project Value',
            required=False
        )
