# SDK for export account users from cognito user pool

## Requirements

- python >= >=3.14.5
- pyenv
- uv

## Configuration

| Environment | Detail | Default | Required | Type |
| ----------- | ------ | ------- | -------- | ---- |
| USER_POOL_ID | user pool for migrate | - | true | string |
| CLIENT_ID | client id for connect pool | - | false | string |
| USER_DOMAIN | domain of user pool | - | false | string |
| AWS_REGION | aws account region | - | false | string |
| AWS_ACCESS_KEY | aws access key | - | false | string |
| AWS_SECRET_KEY | aws secret key | - | false | string |

## Running

### before running, you should export aws credential first

for unix base (macOs, linux, etc.)

```bash
export AWS_ACCESS_KEY_ID=...
export AWS_SECRET_ACCESS_KEY=...
```

for windows

```bash
set AWS_ACCESS_KEY_ID=...
set AWS_SECRET_ACCESS_KEY=...
```

### then run

```bash
uv pip install -e .
```

```bash
python main.py --method [method] -o [output]
```

| Argument Name | Key | Detail | Default | Required | Type |
| ------------- | --- | ------ | ------- | -------- | ---- |
| method | -m or --method | method for running script | exports | false | exports |
| output | -o or --output | output for cognito user | ./output/output.csv | false | string |
